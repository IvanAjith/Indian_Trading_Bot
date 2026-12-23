"""Running totals for the end-of-day Telegram summary (added 23 Dec 2026): today, month to date, year to date and since the start.
Information only - it reads the journal and changes no trade, score or rule.

History comes from the journal-data branch (the workflow clones it before the session and sets TB_HISTORY_DIR); today's trades come from
the local journal/ folder, which the bot writes as trades close. Only ALERTED trades count (the ones you were told to take); silent
paper trades and the index-trigger tests are left out. Plan A = the full plan, Plan B = 1 lot sold at Target 1. Percentages are profit
divided by the money invested in those trades. 'After est. charges' uses the charges stored in the journal row (or the estimate)."""
import datetime as dt
import json
import os

import charges
import config


def _rows(directory):
    path = os.path.join(directory or "", "trades.jsonl")
    out = []
    if not directory or not os.path.exists(path):
        return out
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("alerted") and r.get("variant") != "index_trigger" and not r.get("manual") and r.get("date"):
                out.append(r)
    return out


def _chg(r, key, cap_key, ret_key, sell_orders):
    v = r.get(key)
    if v is not None:
        return float(v)
    try:
        return float(charges.estimate(r.get(cap_key) or 0.0, r.get(ret_key) or 0.0, sell_orders))
    except Exception:
        return 0.0


def _tot(rows):
    n = len(rows)
    a = sum(r.get("a_pnl") or 0.0 for r in rows)
    b = sum(r.get("b_pnl") or 0.0 for r in rows)
    ca = sum(r.get("a_capital") or 0.0 for r in rows)
    cb = sum(r.get("b_capital") or 0.0 for r in rows)
    ch = sum(_chg(r, "est_charges_b", "b_capital", "b_returned", 1) for r in rows)
    return {"n": n, "t1": sum(1 for r in rows if r.get("t1_reached")), "wins": sum(1 for r in rows if (r.get("a_pnl") or 0) > 0),
            "a": a, "b": b, "pa": 100 * a / ca if ca else 0.0, "pb": 100 * b / cb if cb else 0.0, "bn": b - ch,
            "pbn": 100 * (b - ch) / cb if cb else 0.0}


def _m(x):
    return f"{'+' if x > 0 else '-' if x < 0 else ''}₹{abs(x):,.0f}"


def _p(x):
    return f"{x:+.1f}%"


def _amt(x):
    return f"{'+' if x > 0 else '-' if x < 0 else ''}₹{abs(x):,.0f}"


def _succ(t):
    return f"{100 * t['t1'] / t['n']:.0f}% ({t['t1']}/{t['n']})" if t["n"] else "-"


def build(history_dir, today_dir, today=None):
    """The running-totals block as Telegram HTML text ('' when there is nothing to show): one monospace table.
    Success % = share of the alerted trades that reached at least Target 1."""
    today = today or dt.date.today()
    iso = today.isoformat()
    local = [r for r in _rows(today_dir) if r["date"] == iso]
    seen = {(r.get("symbol"), r.get("option_type"), r.get("strike"), r.get("entry_clock")) for r in local}
    # Today's trades already saved by an EARLIER run the same day (restart after a cancel) are in the history copy: keep them, once.
    earlier = [r for r in _rows(history_dir) if r["date"] == iso and (r.get("symbol"), r.get("option_type"), r.get("strike"), r.get("entry_clock")) not in seen]
    hist = [r for r in _rows(history_dir) if r["date"] != iso]
    now = earlier + local
    rows = hist + now
    if not rows:
        return ""
    first_d = dt.date.fromisoformat(min(r["date"] for r in rows))
    periods = [("Today", _tot(now)), ("MTD", _tot([r for r in rows if r["date"][:7] == iso[:7]])),
               ("YTD", _tot([r for r in rows if r["date"][:4] == iso[:4]]))]
    if first_d.year != today.year:
        periods.append(("Start", _tot(rows)))
    head = f"{'Period':<7}{'Plan A':>11}{'Plan B':>11}  Success"
    table = [head] + [f"{n:<7}{_amt(t['a']):>11}{_amt(t['b']):>11}  {_succ(t)}" for n, t in periods]
    ret = [f"{'Return':<7}{'A':>11}{'B':>11}"] + [f"{n:<7}{_p(t['pa']):>11}{_p(t['pb']):>11}" for n, t in periods if t["n"]]
    days = len({r["date"] for r in rows})
    return ("\U0001F4C8 <b>Cumulative profit</b> (alerted trades, paper, before charges)\n<pre>" + "\n".join(table) + "\n\n" + "\n".join(ret) + "</pre>\n"
            f"<i>Success = reached at least Target 1. MTD = {today:%b %Y}; YTD = {today.year}"
            f"{' (since ' + first_d.strftime('%d %b') + ')' if first_d.year == today.year else ''}; return = profit / money invested; {days} trading day{'s' if days != 1 else ''}.</i>")


def text_for_summary():
    """Used by main.py at session end; never raises."""
    try:
        return build(os.environ.get("TB_HISTORY_DIR", ""), config.JOURNAL_DIR)
    except Exception as exc:
        print(f"[cumulative] skipped: {exc}")
        return ""
