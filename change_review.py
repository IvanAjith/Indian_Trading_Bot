"""Before/after view of every release, for the weekly meeting.

Rows carry a 'release' stamp (config.RELEASE_TAG at the time of the trade); rows without one are from before the
first stamped release. 'blocked_by' marks silent trades a gate stopped; 'sector_chg_pct' is the second reference
(logged only, never used to decide). Pure reporting: never changes a rule.
"""
import collections


def _st(rows):
    n = len(rows)
    if not n:
        return None
    wins = sum(1 for r in rows if r.get("a_pnl", 0) > 0)
    t1 = sum(1 for r in rows if r.get("t1_reached"))
    a = sum(r.get("a_pnl", 0) for r in rows)
    b = sum(r.get("b_pnl", 0) for r in rows)
    cap = sum(r.get("a_capital", 0) for r in rows)
    ch = [r for r in rows if r.get("est_charges_b") is not None]
    b_net = b - sum(r["est_charges_b"] for r in ch) if ch else None
    return {"n": n, "win": 100 * wins / n, "t1": 100 * t1 / n, "a": a, "b": b, "b_net": b_net,
            "ret": (100 * a / cap) if cap else 0.0, "cap": cap / n if n else 0}


def _money(x):
    return f"{'+' if x > 0 else '-' if x < 0 else ''}₹{abs(x):,.0f}"


def _line(label, s):
    if not s:
        return f"| {label} | 0 | - | - | - | - | - | - |"
    net = _money(s["b_net"]) if s.get("b_net") is not None else "n/a"
    return (f"| {label} | {s['n']} | {s['win']:.0f}% | {s['t1']:.0f}% | {_money(s['a'])} | {_money(s['b'])} | {net} | "
            f"{s['ret']:+.1f}% |")


_HEAD = ["| Group | Trades | Win % | T1 % | Plan A | Plan B | Plan B after est. charges | Return A |", "|---|---|---|---|---|---|---|---|"]


def _agree(r):
    """Did the stock's SECTOR move agree with the trade direction? None if unknown."""
    c = r.get("sector_chg_pct")
    if c is None:
        return None
    if c == 0:
        return None
    return (c > 0) == (r.get("option_type") == "CE")


def _nifty_agree(r):
    c = r.get("nifty_chg_pct")
    if c is None or c == 0:
        return None
    return (c > 0) == (r.get("option_type") == "CE")


def dte(r):
    """Days to expiry of a journal row (the stored value, or worked out from the expiry text for older rows)."""
    import datetime as dt
    if r.get("dte") is not None:
        return r["dte"]
    try:
        return (dt.datetime.strptime(str(r.get("expiry")), "%d%b%Y").date() - dt.date.fromisoformat(r["date"])).days
    except Exception:
        return None


def caution_monitor(rows: list) -> list:
    """What the early caution (premium down CAUTION_DROP_PCT% before T1) and the dip ladder say, from trades logged since 9 Dec.
    'Exit at caution' = sell one lot at the caution price less 1% slippage instead of following the plan (Plan B view)."""
    L = ["### Early-caution monitor (message only; logged since 9 Dec)", ""]
    marked = [r for r in rows if r.get("dip_marks") is not None]
    if not marked:
        return L + ["- no trades logged with dip marks yet", ""]
    cau = [r for r in marked if r.get("caution_at")]
    stops = sum(1 for r in cau if r.get("outcome") == "STOP_BEFORE_T1")
    t1 = sum(1 for r in cau if r.get("t1_reached"))
    gain = sum((r["caution_price"] * 0.99 - r["entry"]) * r["lot_size"] - r.get("b_pnl", 0) for r in cau if r.get("caution_price"))
    L.append(f"- Cautions (alerted + silent): {len(cau)} of {len(marked)} trades; then hit the stop {stops}, reached T1 {t1}, other {len(cau) - stops - t1}. "
             f"Exiting at the caution instead of following the plan: Plan B {_money(gain)} over those trades.")
    al = [r for r in cau if r.get("alerted", True)]
    if al:
        g2 = sum((r["caution_price"] * 0.99 - r["entry"]) * r["lot_size"] - r.get("b_pnl", 0) for r in al if r.get("caution_price"))
        L.append(f"- Alerted trades only (the ones you got the message for): {len(al)}; hit the stop {sum(1 for r in al if r.get('outcome') == 'STOP_BEFORE_T1')}, "
                 f"reached T1 {sum(1 for r in al if r.get('t1_reached'))}; exiting at the caution: Plan B {_money(g2)}.")
    L += ["", "| Fell at least (before T1 or not) | Trades | Hit the stop | Reached T1 |", "|---|---|---|---|"]
    for lvl in ("5", "8", "12", "15"):
        sub = [r for r in marked if lvl in (r.get("dip_marks") or {})]
        if sub:
            L.append(f"| {lvl}% below entry | {len(sub)} | {sum(1 for r in sub if r.get('outcome') == 'STOP_BEFORE_T1')} | {sum(1 for r in sub if r.get('t1_reached'))} |")
    rd = [r for r in cau if r.get("caution_reading")]
    if rd:
        L += ["", "**Does the live reading of the stock separate the outcomes?** (cautions sent with the underlying reading)", "",
              "| Reading at the caution | Cautions | Hit the stop | Reached T1 | Exit-at-caution result (Plan B) |", "|---|---|---|---|---|"]
        for key, label in (("confirming", "stock confirming the loss"), ("mixed", "mixed"), ("bleed", "stock not turned (premium bleed)")):
            sub = [r for r in rd if (r["caution_reading"] or {}).get("reading") == key]
            if sub:
                g = sum((r["caution_price"] * 0.99 - r["entry"]) * r["lot_size"] - r.get("b_pnl", 0) for r in sub if r.get("caution_price"))
                L.append(f"| {label} | {len(sub)} | {sum(1 for r in sub if r.get('outcome') == 'STOP_BEFORE_T1')} | "
                         f"{sum(1 for r in sub if r.get('t1_reached'))} | {_money(g)} |")
    L += ["", "> Early days: a hint only. The decision to keep, tighten or drop the caution is made at the weekly meeting.", ""]
    return L


def index_trigger_table(rows: list) -> list:
    """Silent index-trigger test (index_triggers.py): NIFTY / BANKNIFTY / FINNIFTY paper trades by trigger and side. Never alerted; they are kept out
    of every other table. The decision to alert on any trigger is made at a weekly meeting."""
    L = ["## Index intraday triggers (silent test - no alerts, not in the other tables)", ""]
    if not rows:
        return L + ["- no trigger trades yet (first logged from 11 Dec)", ""]
    L += ["| Index | Trigger | Side | Trades | Win % | Reached T1 | Plan A | Plan B | Avg entry |", "|---|---|---|---|---|---|---|---|---|"]
    keys = sorted({(r.get("symbol"), r.get("trigger"), r.get("option_type")) for r in rows}, key=lambda k: (str(k[0]), str(k[1]), str(k[2])))
    for sym, trig, side in keys:
        sub = [r for r in rows if (r.get("symbol"), r.get("trigger"), r.get("option_type")) == (sym, trig, side)]
        n = len(sub)
        wins = sum(1 for r in sub if (r.get("a_pnl") or 0) > 0)
        t1 = sum(1 for r in sub if r.get("t1_reached"))
        ent = sorted((r.get("entry_clock") or "") for r in sub if r.get("entry_clock"))
        over = sum(1 for r in sub if r.get("over_budget_tracked"))
        sym = f"{sym} (over budget, data only)" if over == n else (f"{sym} (part over budget)" if over else sym)
        L.append(f"| {sym} | {trig} | {'puts' if side == 'PE' else 'calls'} | {n} | {100 * wins // n}% | {t1} ({100 * t1 // n}%) | "
                 f"{_money(sum(r.get('a_pnl') or 0 for r in sub))} | {_money(sum(r.get('b_pnl') or 0 for r in sub))} | {ent[len(ent) // 2] if ent else '-'} |")
    for trig in sorted({r.get("trigger") for r in rows if r.get("trigger")}):
        sub = [r for r in rows if r.get("trigger") == trig]
        L.append(f"| all | {trig} | both | {len(sub)} | {100 * sum(1 for r in sub if (r.get('a_pnl') or 0) > 0) // len(sub)}% | "
                 f"{sum(1 for r in sub if r.get('t1_reached'))} | {_money(sum(r.get('a_pnl') or 0 for r in sub))} | {_money(sum(r.get('b_pnl') or 0 for r in sub))} | |")
    L += ["", "> Paper trades on the at-the-money NIFTY/BANKNIFTY/FINNIFTY contract, one per index, trigger and side per day. BANKNIFTY/FINNIFTY lots cost over the Rs 20,000 budget, so those rows are data only (Plan A/B rupees there are far larger than a Rs 50,000 account could take). Tiny samples: a hint only.", ""]
    return L


def giveback_monitor(rows: list) -> list:
    """Profit-giveback note (peak >= GIVEBACK_MIN_PEAK_PCT% before T1, then back near cost): what happened next, from trades logged since 11 Dec.
    'Exit at giveback' = sell one lot at the giveback price less 1% slippage instead of following the plan (Plan B view)."""
    L = ["### Profit-giveback monitor (message only; logged since 11 Dec)", ""]
    fired = [r for r in rows if r.get("giveback_at")]
    if not fired:
        return L + ["- no giveback notes logged yet", ""]
    def stat(sub):
        stops = sum(1 for r in sub if r.get("outcome") == "STOP_BEFORE_T1")
        t1 = sum(1 for r in sub if r.get("t1_reached"))
        gain = sum((r["giveback_price"] * 0.99 - r["entry"]) * r["lot_size"] - r.get("b_pnl", 0) for r in sub if r.get("giveback_price"))
        return stops, t1, gain
    for label, sub in (("alerted + silent", fired), ("alerted only (the ones you got the note for)", [r for r in fired if r.get("alerted", True)])):
        if sub:
            stops, t1, gain = stat(sub)
            L.append(f"- {label}: {len(sub)} trades; then hit the stop {stops}, reached T1 {t1}, other {len(sub) - stops - t1}. "
                     f"Exiting at the giveback instead of the plan: Plan B {_money(gain)}.")
    rd = [r for r in fired if r.get("giveback_reading")]
    if rd:
        L += ["", "| Reading at the giveback | Trades | Hit the stop | Reached T1 | Exit-at-giveback result (Plan B) |", "|---|---|---|---|---|"]
        for key, label in (("confirming", "stock reversed"), ("mixed", "mixed"), ("bleed", "stock not reversed (momentum faded)")):
            sub = [r for r in rd if (r["giveback_reading"] or {}).get("reading") == key]
            if sub:
                stops, t1, gain = stat(sub)
                L.append(f"| {label} | {len(sub)} | {stops} | {t1} | {_money(gain)} |")
    L += ["", "> Early days: a hint only. Keep / tighten / drop is decided at the weekly meeting.", ""]
    return L


def markdown(rows: list) -> list:
    L = ["## Release before/after (what changed and how the trades moved)", ""]
    if not rows:
        return L + ["- no trades yet", ""]
    by = collections.OrderedDict()
    for r in sorted(rows, key=lambda r: r.get("date", "")):
        by.setdefault(r.get("release") or "before 7 Dec release (no stamp)", []).append(r)
    for alerted, title in ((True, "Alerted trades"), (False, "Silent trades")):
        L += [f"### {title}, by release", ""] + _HEAD
        for rel, rs in by.items():
            sub = [r for r in rs if bool(r.get("alerted", True)) == alerted]
            L.append(_line(rel, _st(sub)))
        L.append("")
    blocked = [r for r in rows if r.get("blocked_by")]
    L += ["### What the gates blocked (silent paper trades that WOULD have been alerts)", "",
          "If these win a lot, the gate costs money; if they lose, it saves money.", ""] + _HEAD
    for g in sorted({r["blocked_by"] for r in blocked}):
        L.append(_line(g, _st([r for r in blocked if r["blocked_by"] == g])))
    if not blocked:
        L.append("| none yet | 0 | - | - | - | - | - | - |")
    L.append("")
    stock = [r for r in rows if r.get("sector_chg_pct") is not None]
    L += ["### Second reference: SECTOR direction (logged only, not used by any rule)", "",
          "Alerted + gate-blocked trades, by whether the sector moved the same way as the trade, crossed with NIFTY.", ""] + _HEAD
    cells = collections.defaultdict(list)
    for r in stock:
        if not (r.get("alerted", True) or r.get("blocked_by")):
            continue
        sa, na = _agree(r), _nifty_agree(r)
        key = ("sector agrees" if sa else "sector against" if sa is False else "sector flat") + " / " + \
              ("NIFTY agrees" if na else "NIFTY against" if na is False else "NIFTY flat")
        cells[key].append(r)
    for k in sorted(cells):
        L.append(_line(k, _st(cells[k])))
    if not cells:
        L.append("| no sector data yet | 0 | - | - | - | - | - | - |")
    L.append("")
    L += ["### Expiry-day (0 days to expiry) trades vs the rest", "",
          "Same-day-expiry options swing very fast and are hard to follow live; shown separately so they do not hide the normal picture.", ""] + _HEAD
    for label, fn in (("expiry day (0 DTE)", lambda r: dte(r) == 0), ("1-3 days to expiry", lambda r: dte(r) is not None and 1 <= dte(r) <= 3),
                      ("4+ days to expiry", lambda r: dte(r) is not None and dte(r) >= 4)):
        for alerted, tag in ((True, "alerted"), (False, "silent")):
            sub = [r for r in rows if fn(r) and bool(r.get("alerted", True)) == alerted]
            if sub:
                L.append(_line(f"{label}, {tag}", _st(sub)))
    L.append("")
    L += caution_monitor(rows)
    L += giveback_monitor(rows)
    L.append("> Few trades per row early on: read as hints. Decide at the meeting whether sector earns a place beside NIFTY.")
    L.append("")
    return L


# ---- real-money checklist (decision 4, 4 Dec 2026) ---------------------------------------------------------------
REAL_MONEY_FROM = "2026-12-07"      # the criteria count trades from this release on
MIN_WEEKS, MIN_ALERTS = 4, 80
GOOD_WIN, GOOD_T1 = 45.0, 35.0      # "near the gated week" (about 50% win, 40% T1) with a little room
MAX_WEEK_DRAWDOWN_B = -5000.0       # Plan B, per week, on Rs 50,000


def real_money_checklist(rows: list) -> list:
    import datetime as dt
    al = [r for r in rows if r.get("alerted", True) and (r.get("date") or "") >= REAL_MONEY_FROM and not r.get("manual")]
    weeks = collections.OrderedDict()
    for r in sorted(al, key=lambda r: r["date"]):
        d = dt.date.fromisoformat(r["date"])
        weeks.setdefault((d - dt.timedelta(days=d.weekday())).isoformat(), []).append(r)
    s = _st(al) or {"n": 0, "win": 0.0, "t1": 0.0}
    wk_b = {k: sum(r.get("b_pnl", 0) - (r.get("est_charges_b") or 0) for r in v) for k, v in weeks.items()}
    pos_weeks = sum(1 for v in wk_b.values() if v > 0)
    worst = min(wk_b.values()) if wk_b else 0.0
    checks = [
        (len(weeks) >= MIN_WEEKS and len(al) >= MIN_ALERTS,
         f"1. At least {MIN_WEEKS} weeks and {MIN_ALERTS}+ alerts since {REAL_MONEY_FROM}: {len(weeks)} week(s), {len(al)} alerts"),
        (len(weeks) >= MIN_WEEKS and pos_weeks >= 3,
         f"2. Plan B positive in 3 of {MIN_WEEKS} weeks (after estimated charges where logged): {pos_weeks} of {len(weeks)} week(s) positive"),
        (len(al) >= 20 and s["win"] >= GOOD_WIN and s["t1"] >= GOOD_T1,
         f"3. Win rate >= {GOOD_WIN:.0f}% and T1 rate >= {GOOD_T1:.0f}% (needs 20+ alerts): {s['win']:.0f}% win, {s['t1']:.0f}% T1"),
        (bool(weeks) and worst >= MAX_WEEK_DRAWDOWN_B,
         f"4. Worst week for Plan B no worse than {_money(MAX_WEEK_DRAWDOWN_B)}: worst so far {_money(worst) if weeks else 'n/a'}"),
    ]
    L = ["## Real-money checklist (decision 4 - real money planned Feb/Mar 2027; this is only a progress check)", ""]
    for ok, text in checks:
        L.append(f"- {'✅' if ok else '⬜'} {text}")
    L.append("- ⬜ 5. You followed every alert and exit alert in real time for a full week: your own call, not measured here")
    L.append("- ⬜ 6. Start with 1 lot per trade; review after 2 weeks before adding size")
    L.append(f"\n**Criteria met: {sum(1 for ok, _ in checks if ok)} of 4 measured (+ 2 are your own).**")
    L.append("")
    return L


def trailing_last_lot(journal_dir: str, day: str, rows_all: list = None, trails=(8.0, 12.0)) -> list:
    """Replay only: for alerted trades that sold their last lot at the final target (T2 stocks / T3 indexes), the after-exit price path
    shows what a TRAILING last lot would have done instead (sold when the premium falls `trail`% from its peak after the target,
    or at the last price seen). Gain is per lot sold, in Rs, versus the fixed exit. Never changes a live exit."""
    import json
    import os
    path = os.path.join(journal_dir or "", f"after-exit-{day}.jsonl")
    L = ["## Trailing last-lot test (replay only; live exits unchanged)", ""]
    if not journal_dir or not os.path.exists(path):
        return L + ["- no after-exit data today", ""]
    lots = {(r.get("date"), r.get("symbol"), r.get("option_type"), r.get("strike")): r.get("lot_size") for r in (rows_all or [])}
    rows = []
    for line in open(path, encoding="utf-8"):
        try:
            x = json.loads(line)
        except ValueError:
            continue
        if x.get("alerted") and x.get("exit_level") in ("T2", "T3") and x.get("path"):
            rows.append(x)
    if not rows:
        return L + ["- no trade sold its last lot at the final target today", ""]
    for tr in trails:
        gain, shown = 0.0, []
        for x in rows:
            peak = x["exit_price"]
            sold = x.get("last_price", x["exit_price"])
            for _, p in x["path"]:
                peak = max(peak, p)
                if p <= peak * (1 - tr / 100.0):
                    sold = p
                    break
            lot = x.get("lot_size") or lots.get((x.get("date"), x.get("symbol"), x.get("option_type"), x.get("strike"))) or 1
            g = (sold - x["exit_price"]) * lot
            gain += g
            shown.append(f"{x['symbol']} {_money(g)}")
        L.append(f"- Trail {tr:g}% from the peak: {len(rows)} trade(s), last lot would have made {_money(gain)} more/less than the fixed exit ({', '.join(shown[:6])}).")
    return L + ["> Few trades: a hint only. Gains are for the one lot that would have trailed.", ""]


def day_limit_log_table(journal_dir: str) -> list:
    """Backend log of the daily-limit ideas (journal/daylimits-<date>.jsonl, written by day_limits.record from 14 Dec): for each day, when the old fixed
    +5,000 lock level, the protect conditions and the loss limits were first met, and where the day ended - so every limit idea can be judged later."""
    import glob
    import json
    import os
    L = ["## Daily limit log (backend; notes are information only)", ""]
    files = sorted(glob.glob(os.path.join(journal_dir or "", "daylimits-*.jsonl")))
    if not files:
        return L + ["- no daily-limit log yet (starts 14 Dec)", ""]
    L += ["| Day | Plan | Fixed lock level first met | Protect first met (3+ T1, day up 3,000+, trade open) | Loss limit (closed) | Day high | Day end |", "|---|---|---|---|---|---|---|"]
    for f in files[-10:]:
        rows = []
        with open(f, encoding="utf-8") as fh:
            for line in fh:
                try:
                    rows.append(json.loads(line))
                except ValueError:
                    pass
        if not rows:
            continue
        day = rows[0].get("date")
        for plan in ("A", "B"):
            at = {}
            for r in rows:
                for e in r.get("events") or []:
                    if e.startswith(plan + "_"):
                        at.setdefault(e[2:], r["time"][:5])
            hi = max(rows, key=lambda r: r.get(plan, 0))
            L.append(f"| {day} | {plan} | {at.get('lock', '-')} | {at.get('protect', '-')} | {at.get('loss_closed', '-')} | "
                     f"{_money(hi.get(plan, 0))} at {hi['time'][:5]} | {_money(rows[-1].get(plan, 0))} |")
    return L + [""]


def score_trail_table(journal_dir: str) -> list:
    """Data-only look at the score trail (journal/scores-<date>.jsonl, from 14 Dec): for stocks that reached 70, when they first scored 60 / 65 / 70,
    i.e. how much lead time a rising score would have given before the alert. Used to test 'alert when the score is rising' ideas later."""
    import glob
    import json
    import os
    L = ["## Score trail (data only: how early a rising score could have flagged the alerts)", ""]
    files = sorted(glob.glob(os.path.join(journal_dir or "", "scores-*.jsonl")))
    if not files:
        return L + ["- no score trail yet (starts 14 Dec)", ""]
    L += ["| Day | Stocks that reached 70 | Median minutes from first 60 to 70 | From first 65 to 70 | Stocks that reached 65-69 and never 70 |", "|---|---|---|---|---|"]
    def mins(t):
        return int(t[:2]) * 60 + int(t[3:5])
    for f in files[-10:]:
        first = {}
        top = {}
        for line in open(f, encoding="utf-8"):
            try:
                d = json.loads(line)
            except ValueError:
                continue
            k = (d["s"], d["b"])
            top[k] = max(top.get(k, 0), d["sc"])
            for lvl in (60, 65, 70):
                if d["sc"] >= lvl:
                    first.setdefault((k, lvl), d["t"])
        reached = [k for k, v in top.items() if v >= 70]
        g60 = sorted(mins(first[(k, 70)]) - mins(first[(k, 60)]) for k in reached if (k, 60) in first)
        g65 = sorted(mins(first[(k, 70)]) - mins(first[(k, 65)]) for k in reached if (k, 65) in first)
        near = sum(1 for k, v in top.items() if 65 <= v < 70)
        med = lambda xs: (f"{xs[len(xs) // 2]} min" if xs else "-")
        L.append(f"| {os.path.basename(f)[7:17]} | {len(reached)} | {med(g60)} | {med(g65)} | {near} |")
    return L + [""]


# ---- risk/reward grid (18 Dec 2026 meeting; REPLAY ONLY, never changes a live target or stop) ---------------------------------
RR_NEW_DAYS_SINCE = "2026-12-16"          # days from the current live rule set: the only fair out-of-sample days
RR_COMBOS = ((20, 15, "live: stop 20%, T1 +15%"), (20, 20, "T1 +20% (T2 = 2 x T1)"), (20, 25, "T1 +25% (T2 = 2 x T1)"), (25, 20, "stop 25%, T1 +20%"), (15, 20, "stop 15%, T1 +20%"))


def _rr_full_path(r: dict, after: dict) -> list:
    path = list(r.get("path") or [])
    extra = after.get((r.get("date"), r.get("symbol"), r.get("option_type"), r.get("strike"), round(r.get("entry") or 0, 2)))
    return path + (extra or [])


def _rr_sim(entry: float, path: list, stop_pct: float, t1_pct: float, slip: float = 0.99):
    """(plan B %, plan A %, kind) of one trade replayed on its premium path. B = 1 lot sold at T1; A = lot 1 at T1, lot 2 at T2 (2 x T1)
    with the stop moved to cost after T1. A full stop fills at the observed price; the cost stop fills at cost (same as the live fill model)."""
    if not path or not entry:
        return None
    stop, t1, t2 = entry * (1 - stop_pct / 100), entry * (1 + t1_pct / 100), entry * (1 + 2 * t1_pct / 100)
    lot1 = None
    for _ts, p in path:
        if lot1 is None:
            if p <= stop:
                v = (p * slip / entry - 1) * 100
                return v, v, "stop"
            if p >= t1:
                lot1 = (p * slip / entry - 1) * 100
                if p >= t2:
                    return lot1, (lot1 + (p * slip / entry - 1) * 100) / 2, "t2"
        else:
            if p >= t2:
                return lot1, (lot1 + (p * slip / entry - 1) * 100) / 2, "t2"
            if p <= entry:
                return lot1, (lot1 + (slip - 1) * 100) / 2, "t1"
    last = (path[-1][1] * slip / entry - 1) * 100
    return (lot1, (lot1 + last) / 2, "t1") if lot1 is not None else (last, last, "sq")


def rr_grid_table(alert_rows: list, journal_dir: str, title: str = "## Risk/reward grid (replay only: live stops and targets unchanged)") -> list:
    """How the live alerts (stock alerts with a premium path) would have ended under other stop / Target 1 levels. Replay only."""
    import glob
    import json
    import os
    after = {}
    for f in glob.glob(os.path.join(journal_dir or "", "after-exit-*.jsonl")):
        for line in open(f, encoding="utf-8"):
            try:
                a = json.loads(line)
                after[(a["date"], a["symbol"], a["option_type"], a["strike"], round(a["entry"], 2))] = a.get("path") or []
            except (ValueError, KeyError):
                continue
    rows = [r for r in alert_rows if r.get("path") and not r.get("is_index")]
    L = [title, "",
         "How the live-rule stock alerts would have ended with other stop / Target 1 levels (1-minute premium paths; Plan B = 1 lot sold at T1, "
         "Plan A = 1 lot at T1 + 1 lot at 2 x T1). 'Wipes' = full stops needed to cancel the average T1 win. The all-days columns are in-sample; "
         f"judge a change on the 'since {RR_NEW_DAYS_SINCE}' columns.", "",
         f"| Setting | Alerts | T1 % | Stop % | One stop wipes (T1 wins) | Plan B all days | Plan A all days | Plan B since {RR_NEW_DAYS_SINCE} | Plan A since {RR_NEW_DAYS_SINCE} |",
         "|---|---|---|---|---|---|---|---|---|"]
    if not rows:
        return L[:-2] + ["- no alert with a premium path yet", ""]
    for stop, t1, label in RR_COMBOS:
        res = []
        for r in rows:
            s = _rr_sim(r["entry"], _rr_full_path(r, after), stop, t1)
            if s:
                cost = r["entry"] * r["lot_size"]
                res.append((r["date"], s[0] / 100 * cost, s[1] / 100 * cost * 2, s[2]))
        if not res:
            continue
        n = len(res)
        wins = [x[1] for x in res if x[3] in ("t1", "t2")]
        loss = [x[1] for x in res if x[3] == "stop"]
        wipes = (abs(sum(loss) / len(loss)) / (sum(wins) / len(wins))) if wins and loss else 0.0
        new = [x for x in res if x[0] >= RR_NEW_DAYS_SINCE]
        L.append(f"| {label} | {n} | {100 * len(wins) / n:.0f}% | {100 * len(loss) / n:.0f}% | {wipes:.2f} | {sum(x[1] for x in res):+,.0f} | {sum(x[2] for x in res):+,.0f} | "
                 f"{sum(x[1] for x in new):+,.0f} ({len(new)}) | {sum(x[2] for x in new):+,.0f} |")
    return L + [""]
