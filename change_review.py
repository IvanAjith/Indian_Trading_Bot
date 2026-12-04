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
    return {"n": n, "win": 100 * wins / n, "t1": 100 * t1 / n, "a": a, "b": b,
            "ret": (100 * a / cap) if cap else 0.0, "cap": cap / n if n else 0}


def _money(x):
    return f"{'+' if x > 0 else '-' if x < 0 else ''}₹{abs(x):,.0f}"


def _line(label, s):
    if not s:
        return f"| {label} | 0 | - | - | - | - | - |"
    return (f"| {label} | {s['n']} | {s['win']:.0f}% | {s['t1']:.0f}% | {_money(s['a'])} | {_money(s['b'])} | "
            f"{s['ret']:+.1f}% |")


_HEAD = ["| Group | Trades | Win % | T1 % | Plan A | Plan B | Return A |", "|---|---|---|---|---|---|---|"]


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
        L.append("| none yet | 0 | - | - | - | - | - |")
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
        L.append("| no sector data yet | 0 | - | - | - | - | - |")
    L.append("")
    L.append("> Few trades per row early on: read as hints. Decide at the meeting whether sector earns a place beside NIFTY.")
    L.append("")
    return L
