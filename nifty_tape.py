"""NIFTY tape (31 Dec 2026, data only): one compact row per scan with everything the bot already downloads about NIFTY and the market, so that
NIFTY candidate rules can be tested on REAL option prices later instead of a model. It changes no alert, score, gate or trade.

Per scan (about every 100 seconds) -> journal/nifty-tape-<date>.jsonl:
  spot, previous close, day change; the nearest-expiry option chain around the money (ATM and 2 strikes each side: CE/PE price, IV, volume,
  open interest, OI change); put/call OI ratio, the strikes with the most call / put open interest (the 'walls'); market breadth (share of the
  F&O stocks above yesterday's close, average and median stock move, the biggest index weights' moves); BANKNIFTY / FINNIFTY day change.
Never raises."""
import datetime as dt
import json
import os
import statistics

HEAVY = ("RELIANCE", "HDFCBANK", "ICICIBANK", "INFY", "TCS", "BHARTIARTL", "ITC", "SBIN", "LT", "AXISBANK", "KOTAKBANK", "HINDUNILVR")
INDEXES = ("NIFTY", "BANKNIFTY", "FINNIFTY", "MIDCPNIFTY")


def _exp(s):
    try:
        return dt.datetime.strptime(str(s).upper(), "%d%b%Y").date()
    except Exception:
        return dt.date.max


def _q(q):
    return {"ltp": round(float(q.ltp), 2), "iv": round(float(q.iv or 0), 2), "vol": int(q.volume or 0), "oi": int(q.oi or 0),
            "oichg": round(float(q.oi_change_pct or 0), 2)}


def build_row(snap_by_symbol, now=None):
    nf = snap_by_symbol.get("NIFTY")
    if nf is None or not getattr(nf, "spot", 0) or not getattr(nf, "prev_close", 0):
        return None
    now = now or dt.datetime.now()
    row = {"time": now.strftime("%H:%M:%S"), "spot": round(float(nf.spot), 2), "prev_close": round(float(nf.prev_close), 2),
           "day_chg": round((nf.spot / nf.prev_close - 1) * 100, 3)}
    chain = [q for q in (nf.option_chain or []) if getattr(q, "ltp", 0)]
    if chain:
        exp = min({q.expiry for q in chain}, key=_exp)
        near = [q for q in chain if q.expiry == exp]
        strikes = sorted({float(q.strike) for q in near}, key=lambda k: abs(k - nf.spot))
        atm = strikes[0]
        step = sorted(strikes)[1] - sorted(strikes)[0] if len(strikes) > 1 else 50.0
        legs = {}
        for q in near:
            k = round((float(q.strike) - atm) / step) if step else 0
            if abs(k) <= 2:
                legs.setdefault(str(k), {"strike": float(q.strike)})[q.option_type] = _q(q)
        ce_oi = sum(int(q.oi or 0) for q in near if q.option_type == "CE")
        pe_oi = sum(int(q.oi or 0) for q in near if q.option_type == "PE")
        cw = max((q for q in near if q.option_type == "CE"), key=lambda q: q.oi or 0, default=None)
        pw = max((q for q in near if q.option_type == "PE"), key=lambda q: q.oi or 0, default=None)
        row.update({"expiry": exp, "dte": (_exp(exp) - now.date()).days, "atm": atm, "lot": int(getattr(near[0], "lot_size", 0) or 0), "legs": legs,
                    "pcr_oi": round(pe_oi / ce_oi, 3) if ce_oi else None, "call_wall": float(cw.strike) if cw else None,
                    "put_wall": float(pw.strike) if pw else None, "call_wall_oi": int(cw.oi) if cw else None, "put_wall_oi": int(pw.oi) if pw else None})
    chg = {}
    for s, sn in snap_by_symbol.items():
        try:
            if sn.prev_close and sn.spot:
                chg[s] = (sn.spot / sn.prev_close - 1) * 100
        except Exception:
            continue
    stocks = [v for s, v in chg.items() if s not in INDEXES]
    if stocks:
        row.update({"n_stocks": len(stocks), "up_share": round(sum(1 for v in stocks if v > 0) / len(stocks), 3), "stk_mean": round(statistics.mean(stocks), 3),
                    "stk_median": round(statistics.median(stocks), 3), "up_1pct": round(sum(1 for v in stocks if v >= 1) / len(stocks), 3),
                    "dn_1pct": round(sum(1 for v in stocks if v <= -1) / len(stocks), 3)})
    row["heavy"] = {s: round(chg[s], 2) for s in HEAVY if s in chg}
    row["other_idx"] = {s: round(chg[s], 2) for s in INDEXES if s in chg and s != "NIFTY"}
    return row


def record(snap_by_symbol, journal_dir, now=None):
    try:
        now = now or dt.datetime.now()
        row = build_row(snap_by_symbol, now)
        if not row:
            return
        os.makedirs(journal_dir, exist_ok=True)
        with open(os.path.join(journal_dir, f"nifty-tape-{now.date().isoformat()}.jsonl"), "a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    except Exception as exc:
        print(f"[nifty_tape] skipped: {exc}")
