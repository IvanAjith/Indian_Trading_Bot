"""Numbers for the weekly meeting pack: the decision ladder and package tweaks, replayed on ALL journal rows (alerted, silent and pkg_twin rows).
Usage: python pack_numbers.py <repo_dir> <journal_dir>      (needs the bot repo for rule_lab / config)"""
import sys, collections, datetime as dt
repo, jd = sys.argv[1], sys.argv[2]
sys.path.insert(0, repo)
import config, rule_lab as rl, weekly_review as wr

rows = [r for r in wr.load(jd) if r.get("date") and not r.get("manual")] + [t for t in wr.load(jd, twins=True)]
rl.load_nifty_paths(jd)
SAVE = {k: getattr(config, k) for k in ("BLOCK_AGAINST_DAY_MOVE_PCT", "BLOCK_AGAINST_NIFTY", "NIFTY_DEAD_ZONE_PCT", "PACKAGE_LIVE", "NO_ALERTS_AFTER",
                                      "STOCK_PUT_MIN_NIFTY_DOWN_PCT", "STOCK_VOLUME_RATIO_MIN", "STOCK_MIN_PREMIUM", "EARLY_ALERT_SCORE")}

def setcfg(**kw):
    for k, v in SAVE.items():
        setattr(config, k, v)
    for k, v in kw.items():
        setattr(config, k, v)

def mins(c):
    h, m = (c or "15:10").split(":")[:2]
    return int(h) * 60 + int(m)

def week(d):
    x = dt.date.fromisoformat(d)
    return (x - dt.timedelta(days=x.weekday())).isoformat()

def realistic_b(sel, cap=50000):
    tot, taken = 0.0, 0
    for d in sorted({r["date"] for r in sel}):
        held = []
        for r in sorted([r for r in sel if r["date"] == d], key=lambda r: r["entry_clock"]):
            t = mins(r["entry_clock"])
            held = [h for h in held if h[0] > t]
            c = r.get("b_capital") or 0
            if sum(h[1] for h in held) + c <= cap:
                end = r.get("t1_clock") if r.get("t1_reached") and r.get("t1_clock") else r.get("exit_clock")
                held.append((mins(end), c)); tot += r.get("b_pnl") or 0; taken += 1
    return tot, taken

def max_open(sel):
    best = 0
    for d in {r["date"] for r in sel}:
        ev = []
        for r in sel:
            if r["date"] == d:
                ev += [(mins(r["entry_clock"]), 1), (mins(r.get("exit_clock")), -1)]
        cur = 0
        for _, x in sorted(ev):
            cur += x; best = max(best, cur)
    return best

def stats(name, **cfg):
    setcfg(**cfg)
    idx = rl._alert_set(rows)
    sel = [rows[i] for i in sorted(idx)]
    n = len(sel)
    if not n:
        return f"| {name} | 0 | | | | | | | |"
    t1 = sum(1 for r in sel if r.get("t1_reached"))
    a = sum(r.get("a_pnl") or 0 for r in sel); b = sum(r.get("b_pnl") or 0 for r in sel)
    ch = sum(r.get("est_charges_b") or 80 for r in sel); cb = sum(r.get("b_capital") or 0 for r in sel)
    wk = collections.defaultdict(float)
    for r in sel:
        wk[week(r["date"])] += (r.get("b_pnl") or 0) - (r.get("est_charges_b") or 80)
    days = collections.defaultdict(float)
    for r in sel:
        days[r["date"]] += r.get("b_pnl") or 0
    real, taken = realistic_b(sel)
    pos = sum(1 for v in wk.values() if v > 0)
    return (f"| {name} | {n} | {100*t1/n:.0f}% | {a:+,.0f} | {b:+,.0f} ({100*b/cb:+.1f}%) | {b-ch:+,.0f} | {pos} of {len(wk)} | "
            f"{min(days.values()):+,.0f} | {real:+,.0f} ({taken} of {n}) | {max_open(sel)} |")

HEAD = ("| Set | Alerts | T1 | Plan A | Plan B (return) | Plan B after charges | Weeks positive (after charges) | Worst day (B) | Plan B on Rs 50k with real timing | Max open together |\n"
        "|---|---|---|---|---|---|---|---|---|---|")
OFF = dict(BLOCK_AGAINST_DAY_MOVE_PCT=None, BLOCK_AGAINST_NIFTY=False, PACKAGE_LIVE=False, NO_ALERTS_AFTER="14:45")
L = ["## Decision ladder (replay, all journal rows 26 Nov - latest; in-sample except the last sessions)", "", HEAD,
     stats("0 no gates (score 70, cutoff 14:45)", **OFF),
     stats("1 + day-move 0.5% + NIFTY strict gate", **{**OFF, "BLOCK_AGAINST_DAY_MOVE_PCT": 0.5, "BLOCK_AGAINST_NIFTY": True, "NIFTY_DEAD_ZONE_PCT": 0.0}),
     stats("2 + dead zone 0.2% (live until 27 Dec)", **{**OFF, "BLOCK_AGAINST_DAY_MOVE_PCT": 0.5, "BLOCK_AGAINST_NIFTY": True, "NIFTY_DEAD_ZONE_PCT": 0.2}),
     stats("3 + package (live from 28 Dec)"), "",
     "## Package tweaks (one change each, replay on the live package)", "", HEAD,
     stats("package as live"),
     stats("put rule NIFTY <= -0.3% (not -0.5%)", STOCK_PUT_MIN_NIFTY_DOWN_PCT=0.3),
     stats("put rule NIFTY <= -0.4%", STOCK_PUT_MIN_NIFTY_DOWN_PCT=0.4),
     stats("volume floor 0.5x (not 0.8x)", STOCK_VOLUME_RATIO_MIN=0.5),
     stats("put -0.3% + volume 0.5x", STOCK_PUT_MIN_NIFTY_DOWN_PCT=0.3, STOCK_VOLUME_RATIO_MIN=0.5),
     stats("premium floor Rs 3 (not 5)", STOCK_MIN_PREMIUM=3.0),
     stats("early score 65 -> 70 (no early rule)", EARLY_ALERT_SCORE=70.0),
     stats("no 13:30 cutoff (14:45)", NO_ALERTS_AFTER="14:45"), ""]
setcfg()
print("\n".join(L))
