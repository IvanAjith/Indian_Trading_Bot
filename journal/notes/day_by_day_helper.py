"""Day-by-day P&L statement of the ALERTED trades with the rule version that was live that day.
Run: python day_by_day_helper.py <journal_dir> <out_dir>   (writes DAY-BY-DAY-PL.md and day-by-day-pl.csv)
Version = the release tag + gates stamped on that day's journal rows; days before the tags existed are named from the changelog."""
import sys, json, csv, collections, os
jd, out = sys.argv[1], sys.argv[2]
NOTE = {"2026-12-17": "moved stops now fill at the stop level (17 Dec)", "2026-12-22": "volume_raw logging added (data only)", "2026-12-23": "run cancelled 12:14, restarted 12:19; 0 alerts before 12:14", "2026-12-24": "NIFTY -1.0% bearish day; package shadow day 2", "2027-01-01": "flat day, 0 alerts; first day of 50-lot floor and NIFTY tape", "2026-12-31": "flat day; 1 alert (ICICIGI CE, loss); dead zone blocked 10 puts", "2026-12-30": "first January-series day; 8 puts 12:49-13:25 after NIFTY crossed -0.5%; package check revisit trigger met", "2026-12-29": "expiry day; TATACONSUM T1 spike, AMBUJACEM stale-contract alert (guard merged after the session)", "2026-12-28": "PACKAGE LIVE (release 2026-12-28-package): stock score 65 before 11:00, volume 0.8-10x, no alerts from 13:30, premium >= 5, stock puts need NIFTY <= -0.5%"}
rows = []
for l in open(os.path.join(jd, "trades.jsonl"), encoding="utf-8"):
    l = l.strip()
    if not l: continue
    r = json.loads(l)
    if r.get("alerted") and r.get("variant") != "index_trigger" and not r.get("manual"): rows.append(r)
days = collections.OrderedDict()
for r in sorted(rows, key=lambda r: r["date"]): days.setdefault(r["date"], []).append(r)
def ver(rs):
    rel = collections.Counter(r.get("release") for r in rs).most_common(1)[0][0]
    g = collections.Counter(tuple(r.get("gates") or []) for r in rs).most_common(1)[0][0]
    if rel: return rel + " (" + ", ".join(g) + ")"
    return "baseline v2 - no NIFTY gate"
tbl = []; cA = cB = cBn = 0.0
for d, rs in days.items():
    a = sum(r["a_pnl"] for r in rs); b = sum(r["b_pnl"] for r in rs)
    ca = sum(r["a_capital"] for r in rs); cb = sum(r["b_capital"] for r in rs)
    ch = sum(r.get("est_charges_b") or 0 for r in rs); t1 = sum(1 for r in rs if r.get("t1_reached"))
    cA += a; cB += b; cBn += b - ch
    tbl.append(dict(date=d, alerts=len(rs), t1=t1, success=round(100*t1/len(rs)), plan_a=round(a), plan_a_pct=round(100*a/ca, 1), plan_b=round(b), plan_b_pct=round(100*b/cb, 1),
                    plan_b_after_charges=round(b-ch), cum_a=round(cA), cum_b=round(cB), cum_b_after_charges=round(cBn), version=ver(rs), note=NOTE.get(d, "")))
with open(os.path.join(out, "day-by-day-pl.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(tbl[0])); w.writeheader(); w.writerows(tbl)
m = lambda x: ("+" if x > 0 else "-" if x < 0 else "") + "₹{:,}".format(abs(int(x)))
L = ["# Day-by-day P&L (alerted trades, paper) with the rule version live that day", "",
     "Plan A = full plan, Plan B = 1 lot sold at T1; % = profit / money invested that day; Success = reached at least T1; B net = after estimated charges. Regenerate with day_by_day_helper.py after every session.", "",
     "| Date | Alerts | T1 | Success | Plan A | A % | Plan B | B % | B net | Cum A | Cum B | Cum B net | Version live |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for t in tbl:
    L.append("| %s | %d | %d | %d%% | %s | %+.1f%% | %s | %+.1f%% | %s | %s | %s | %s | %s%s |" % (t["date"], t["alerts"], t["t1"], t["success"], m(t["plan_a"]), t["plan_a_pct"], m(t["plan_b"]), t["plan_b_pct"],
        m(t["plan_b_after_charges"]), m(t["cum_a"]), m(t["cum_b"]), m(t["cum_b_after_charges"]), t["version"], (" - " + t["note"]) if t["note"] else ""))
open(os.path.join(out, "DAY-BY-DAY-PL.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("\n".join(L))
