# Risk/reward: one stop wipes the T1 wins (user question, 18 Dec 2026 meeting)
Actual alerts (128): T1 hit 31% (avg +15.7%, B +2,333 / A +4,977), full stop 27% (avg -20.9%, B -3,405 / A -6,811), square-off without T1 42% (avg -4.0%, B -692).
One full stop wipes 1.46 T1 wins (Plan B), 1.37 (Plan A). T1:stop count ratio is 40:34 = 1.18; break-even needs about 1.6+ (square-off drag) -> T1 rate ~37-44% at the current stop share; we are at 31%.
Path replay (1 lot sold at T1; A = 1 lot at T1 + 1 lot at T2=2xT1, stop to cost after T1; fills: full stop at observed price, cost stop at cost):
- Tighter stop (6/8/10/12/15%): stops fire on 28-58% of trades; Plan B total worse than stop 20% (live set: 20%/T1 15 = +13,704; 15% = +4,054; 12% = +2,448 (T1 15); 10% = +1,180; 8% = -2,583; 6% = -6,732). One stop wipes <1 win but you take many more stops.
- Wider T1 with the same stop (20/20): one stop wipes 0.96 wins; live set B +12,937 (vs +13,704), A +31,116 (vs +19,621); score>=70 all-signals set B -33,746 (vs -49,393), A -46,262 (vs -91,226); T1 hit rate falls 38% -> 28%.
- Breakeven-after-+8%/+10% (before T1): neutral to slightly negative on the live set.
- Wider stop 25%: worse.
Caveat: in-sample (same 16 days), 1/min premium paths, T2/T3 moved with T1 in the sim, after-exit paths cover only some trades.
Conclusion for the meeting: tightening the stop does not solve it; the leak is the T1:stop ratio (selection) and the 42% square-off drag. Candidate: T1 +20% (shadow/lab first). Helper: risk_reward_path_replay_helper_2026-12-18.py

## Decision (user, 18 Dec): add the T1 +20% test as a nightly replay-only candidate
Built: change_review.rr_grid_table, shown in the nightly lab note ("Risk/reward grid"): live (20%/T1 +15%), T1 +20%, T1 +25%, stop 15%/T1 +20%, with all-days (in-sample) and since-16-Dec (new days) columns. Live stops/targets unchanged.
First readout on the 53 live-rule stock alerts: live B +13,704 / A +19,621; T1 +20% B +12,937 / A +31,116; T1 +25% B -2,857 / A +7,258; stop 15%/T1 +20% B +1,963 / A +9,536. Since 16 Dec (10 alerts): live B -11,162 / A -25,502; T1 +20% B -10,468 / A -24,807 (no meaningful difference yet).
