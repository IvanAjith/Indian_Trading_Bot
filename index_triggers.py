"""Silent INDEX intraday triggers (NIFTY / BANKNIFTY / FINNIFTY): candidate ways to catch a same-day reversal that the daily-trend scoring cannot see.

SILENT PAPER TRACKING ONLY - no alert, no score, no rule is affected. Each trigger paper-trades separately (variant "index_trigger", tag
`trigger`), at most once per index, trigger and direction per day, so the weekly review can show which trigger (if any) is worth alerting on.

Pure functions over the regime log rows (one every REGIME_CHECK_SECONDS per index): {"time","spot","vwap","above_vwap","ema_up_15m",
"prev_low","prev_high","below_prev_low","above_prev_high","day_change_pct", ...}. They look only at the LATEST row and the ones before it."""
import config


def _mins(row) -> float:
    h, m, s = (int(x) for x in str(row["time"]).split(":"))
    return h * 60 + m + s / 60.0


def _n_since(rows, minutes):
    """Rows no older than `minutes` before the latest row (inclusive of the latest)."""
    t = _mins(rows[-1])
    return [r for r in rows if t - _mins(r) <= minutes]


def prev_level_break(rows):
    """Price has gone through yesterday's low (puts) / high (calls). Not before the first 45 minutes."""
    last = rows[-1]
    if _mins(last) < 9 * 60 + 15 + 45:
        return None
    if last.get("below_prev_low"):
        return "BEARISH"
    if last.get("above_prev_high"):
        return "BULLISH"
    return None


def vwap_flip(rows):
    """Price has been on the OTHER side of the day average (VWAP) within the last hour and has now moved to the opposite side for two readings in a row,
    with the 15-minute EMA9/EMA20 trend agreeing with the new side. Not before 10:15."""
    last = rows[-1]
    if _mins(last) < 10 * 60 + 15 or len(rows) < 4:
        return None
    for want_above, state, ema_ok in ((False, "BEARISH", False), (True, "BULLISH", True)):
        recent = rows[-2:]
        if all(r.get("above_vwap") is want_above for r in recent) and last.get("ema_up_15m") is ema_ok:
            earlier = [r for r in _n_since(rows, 70) if r not in recent]
            if any(r.get("above_vwap") is (not want_above) for r in earlier):
                return state
    return None


def range_break(rows):
    """Change-of-character proxy: price closes beyond the high/low of the previous 60 minutes (ignoring the latest 10) by at least
    RANGE_BREAK_PCT, on the right side of VWAP. Needs about 70 minutes of readings."""
    last = rows[-1]
    t = _mins(last)
    if t < 9 * 60 + 15 + 70:
        return None
    window = [r for r in rows if 10 <= t - _mins(r) <= 70]
    if len(window) < 6:
        return None
    pct = getattr(config, "INDEX_RANGE_BREAK_PCT", 0.05) / 100.0
    lo, hi = min(r["spot"] for r in window), max(r["spot"] for r in window)
    if last["spot"] < lo * (1 - pct) and last.get("above_vwap") is False:
        return "BEARISH"
    if last["spot"] > hi * (1 + pct) and last.get("above_vwap") is True:
        return "BULLISH"
    return None


TRIGGERS = {"prev_level_break": prev_level_break, "vwap_flip": vwap_flip, "range_break": range_break}


def evaluate(rows) -> list:
    """[(trigger_name, 'BEARISH'|'BULLISH'), ...] that fire on the latest row. Never raises."""
    out = []
    if not rows:
        return out
    for name, fn in TRIGGERS.items():
        try:
            state = fn(rows)
        except Exception:
            state = None
        if state:
            out.append((name, state))
    return out
