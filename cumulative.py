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


def _line(label, t):
    if not t["n"]:
        return f"{label}: no alerted trades"
    return (f"<b>{label}</b>: {t['n']} alerts, {t['t1']} reached T1, {t['wins']} profitable\n"
            f"   A {_m(t['a'])} ({_p(t['pa'])}) | B {_m(t['b'])} ({_p(t['pb'])}) | B after est. charges {_m(t['bn'])} ({_p(t['pbn'])})")


def build(history_dir, today_dir, today=None):
    """The running-totals block as Telegram HTML text ('' when there is nothing to show)."""
    today = today or dt.date.today()
    iso = today.isoformat()
    hist = [r for r in _rows(history_dir) if r["date"] != iso]
    now = [r for r in _rows(today_dir) if r["date"] == iso]
    rows = hist + now
    if not rows:
        return ""
    first = min(r["date"] for r in rows)
    first_d = dt.date.fromisoformat(first)
    month = [r for r in rows if r["date"][:7] == iso[:7]]
    year = [r for r in rows if r["date"][:4] == iso[:4]]
    lines = ["\U0001F4C8 <b>Running totals</b> (alerted trades, paper, before charges unless stated)",
             _line(f"Today {today:%d %b}", _tot(now)),
             _line(f"Month to date ({today:%b %Y})", _tot(month))]
    if first_d.year == today.year:
        lines.append(_line(f"Year to date / since start ({first_d:%d %b %Y})", _tot(year)))
    else:
        lines.append(_line(f"Year to date ({today.year})", _tot(year)))
        lines.append(_line(f"Since start ({first_d:%d %b %Y})", _tot(rows)))
    days = len({r["date"] for r in rows})
    lines.append(f"<i>{days} trading day{'s' if days != 1 else ''} with alerts; % = profit / money invested in those trades.</i>")
    return "\n".join(lines)


def text_for_summary():
    """Used by main.py at session end; never raises."""
    try:
        return build(os.environ.get("TB_HISTORY_DIR", ""), config.JOURNAL_DIR)
    except Exception as exc:
        print(f"[cumulative] skipped: {exc}")
        return ""
