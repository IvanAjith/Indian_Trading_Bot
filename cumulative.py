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
    From PACKAGE_START_DATE (28 Dec 2026) the table starts fresh with the package: Today / WTD (week to date, from Monday) / MTD / Package total, all
    counting only package-era trades, followed by one line with the whole history since 26 Nov. Before that date it is the old Today / WTD / MTD / YTD.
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
    start = getattr(config, "PACKAGE_START_DATE", None)
    pkg_era = bool(start) and iso >= start
    monday = (today - dt.timedelta(days=today.weekday())).isoformat()
    base = [r for r in rows if r["date"] >= start] if pkg_era else rows          # the table counts only the package era once it has begun
    wk_from = max(monday, start) if pkg_era else monday
    m_from = max(iso[:7] + "-01", start) if pkg_era else iso[:7] + "-01"
    wk_label = "WTD" if not pkg_era or monday >= start else "WTD*"
    periods = [("Today", _tot([r for r in base if r["date"] == iso])),
               (wk_label, _tot([r for r in base if r["date"] >= wk_from])),
               ("MTD", _tot([r for r in base if r["date"] >= m_from]))]
    if pkg_era:
        if iso >= "2027-01-01":          # new year: a fresh YTD row (from 1 Jan 2027); Package keeps counting from the first package session
            periods.append(("YTD", _tot([r for r in base if r["date"][:4] == iso[:4]])))
        periods.append(("Package", _tot(base)))
    else:
        periods.append(("YTD", _tot([r for r in rows if r["date"][:4] == iso[:4]])))
        if first_d.year != today.year:
            periods.append(("Start", _tot(rows)))
    head = f"{'Period':<8}{'Plan A':>11}{'Plan B':>11}  Success"
    table = [head] + [f"{n:<8}{_amt(t['a']):>11}{_amt(t['b']):>11}  {_succ(t)}" for n, t in periods]
    ret = ([f"{'Return':<8}{'A':>11}{'B':>11}"] + [f"{n:<8}{_p(t['pa']):>11}{_p(t['pb']):>11}" for n, t in periods if t["n"]]) if any(t["n"] for _, t in periods) else []
    days = len({r["date"] for r in base})
    title = (f"\U0001F4C8 <b>Package era from {dt.date.fromisoformat(start):%a %d %b %Y}</b> (alerted trades, paper, before charges)" if pkg_era else
             "\U0001F4C8 <b>Cumulative profit</b> (alerted trades, paper, before charges)")
    out = (title + "\n<pre>" + "\n".join(table) + ("\n\n" + "\n".join(ret) if ret else "") + "</pre>\n"
           f"<i>Success = reached at least Target 1. WTD = week from Monday {dt.date.fromisoformat(monday):%d %b}; MTD = {today:%b %Y}; return = profit / money invested; "
           f"{days} trading day{'s' if days != 1 else ''} in this table.</i>")
    if pkg_era:
        allt = _tot(rows)
        out += (f"\n<i>All history since {first_d:%d %b %Y} (before and after the package): Plan A {_amt(allt['a'])} ({_p(allt['pa'])}), "
                f"Plan B {_amt(allt['b'])} ({_p(allt['pb'])}), success {_succ(allt)}.</i>")
        if iso >= "2027-01-01":          # the closed year stays on the page as one fixed line (31 Dec 2026 request)
            y26 = _tot([r for r in rows if r["date"] < "2027-01-01"])
            if y26["n"]:
                out += (f"\n<i>2026 (26 Nov-31 Dec, closed): Plan A {_amt(y26['a'])} ({_p(y26['pa'])}), Plan B {_amt(y26['b'])} ({_p(y26['pb'])}), "
                        f"success {_succ(y26)}. Since 1 Jan 2027 the YTD row above is the new year.</i>")
    return out


def widget_payload(history_dir, today=None):
    """Numbers for the iPhone home-screen widget (1 Jan 2027): today / week / month / year to date, plus the closed 2026 and the last sessions.
    Calendar periods (week from Monday, month, year), alerted trades only, Plan A and Plan B before charges. Information only."""
    today = today or dt.date.today()
    iso = today.isoformat()
    rows = _rows(history_dir)
    monday = (today - dt.timedelta(days=today.weekday())).isoformat()

    def pack(rs):
        t = _tot(rs)
        return {"n": t["n"], "t1": t["t1"], "a": round(t["a"]), "b": round(t["b"]), "pa": round(t["pa"], 1), "pb": round(t["pb"], 1)}
    all_dates = set()
    path = os.path.join(history_dir or "", "trades.jsonl")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                try:
                    all_dates.add(json.loads(line).get("date"))
                except ValueError:
                    continue
    days = sorted(d for d in all_dates if d and d <= iso)[-12:]
    return {"date": iso, "updated": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "today": pack([r for r in rows if r["date"] == iso]),
            "wtd": pack([r for r in rows if r["date"] >= monday]),
            "mtd": pack([r for r in rows if r["date"][:7] == iso[:7]]),
            "ytd": pack([r for r in rows if r["date"][:4] == iso[:4]]),
            "y2026": pack([r for r in rows if r["date"] < "2027-01-01"]),
            "days": [{"d": d, **{k: v for k, v in pack([r for r in rows if r["date"] == d]).items() if k in ("n", "a", "b")}} for d in days]}


def text_for_summary():
    """Used by main.py at session end; never raises."""
    try:
        return build(os.environ.get("TB_HISTORY_DIR", ""), config.JOURNAL_DIR)
    except Exception as exc:
        print(f"[cumulative] skipped: {exc}")
        return ""
