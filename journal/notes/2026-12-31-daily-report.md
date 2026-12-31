# Daily report - Thu 31 Dec 2026 (package day 4, quiet flat day)

**1. Result:** 1 alert, -Rs 1,295 Plan A (-3.5%), -Rs 648 Plan B (-3.5%). ICICIGI CE 1740, 12:57, entry Rs 53.13 (alert Rs 52.60), score 72: never reached T1 (peak Rs 53.55, trough Rs 47.60, stop Rs 43.13 not hit), squared off 15:10. Week to date (package era, 4 sessions): A +48,568 (+12.7%), B +21,803 (+11.4%), after est. charges about +20,803; success 69% (9 of 13). The week is positive after charges. All history since 26 Nov: A -78,267 (-1.4%), B -45,651 (-1.7%), 39% (71/184).
NIFTY: flat all day (+0.22% at the alert, neutral readings; first bullish 13:08).

**Package check (session 4 of 10):** live package 13 calls, 9 hit target (69%), 2 losses, A +48,568, B +21,803 (+11.4%), after charges +20,803; old-rules replay 18 calls, 13 hit target, 3 losses, A +75,327, B +30,002 (+10.8%), after charges +28,596. Today both rule sets had exactly the same single alert (ICICIGI), so the gap (Rs 7,793 after charges) did not change. Criteria: B after charges above the replay NO; return >= 3% yes; T1 >= 50% yes; gap within Rs 3,000 NO (user's test, 31 Dec: judged by a positive week after charges - positive so far).

**2. Silent winners (5 of 29 silent stock/NIFTY trades reached T1):** KAYNES PE +4,498 (after 13:30), PAGEIND PE +3,128 (after 13:30), PREMIERENE +2,944 (volume 0.06x), WAAREEENER +2,106, ULTRACEMCO +1,481. **3. Losers:** 24 of 29 did not reach T1; silent Plan A -Rs 77,123 (28 puts, 1 call) - a flat day with the stocks' own trend bearish but NIFTY neutral: puts lost. Biggest: PGEL -8,607, BLUESTARCO -8,078, NAUKRI -7,920, BDL -7,556, ASTRAL -5,874.
**4. Alert-timing check:** ICICIGI had a silent twin at 12:39 (score 70.0, -406) and was blocked by the dead zone at 12:40 (NIFTY -0.02%); the alert fired at 12:57 once NIFTY reached +0.22% (barely above the +0.2% dead zone). It was a marginal pass on a flat day and it lost.
**5. Gated:** 12 blocked signals: 10 dead zone, 2 against the day's move. Six of them were puts that the old rules would also have blocked-then-alerted nowhere (dead zone), with silent outcomes: TMPV -4,550, ASTRAL -5,874, BLUESTARCO -8,078, VOLTAS -5,282, PGEL -8,607, WAAREEENER +2,106 = net -Rs 30,285 Plan A (5 lost, 1 won) - the dead zone saved about Rs 30,000 today. The other two: ICICIGI (blocked 12:40, alerted 12:57, lost) and ULTRACEMCO (13:30 signal, no outcome recorded; its 09:59 silent row won +1,481). No twin rows were needed (the old rules would have sent the same one alert).
**6. Bot health:** 234 scans, 202 symbols, first scan 4.2 min, average 70 s (slowest 168 s); API calls 8,815; rate-limit retries 664; 15-minute data 188 ok / 20 failed (9.6%); 936 rows clean. Liquidity of the alert: ICICIGI contract volume 137,550 (393 lots), OI 53,550 - fine.
**Silent index tests:** 12 trigger trades (3 reached T1), Plan A -Rs 60,352 (oversized index lots, data only). NIFTY triggers: vwap_flip PE -1,940 B, range_break CE +1,584 B (T1), vwap_flip CE -2,291 B.
**7. Recommendations:** none to build today. Observation for the meeting: the one alert of a flat day passed the dead zone by 0.02 points and lost - the 0.2% dead zone is working as a filter on flat days (it blocked 6 puts worth about -Rs 30,000 today) but its edge is a cliff, not a band; do not change one rule on one day.
**8. Agenda added:** weekly table is positive after charges; flat-day behaviour of the package (28 Dec 0 alerts, 31 Dec 1 alert, both flat); confirm the success test; R1-R6 as in the draft pack.
**9. Patterns:** replicated - on flat NIFTY days stock puts lose (28 puts, 5 T1 today); single day - a marginal pass (NIFTY +0.22 vs +0.20) on a flat day lost; silent after-13:30 winners again (KAYNES, PAGEIND +7,600 A) - the 13:30 cutoff cost 2 winners today and 1 loser (replay: no 13:30 cutoff has T1 67% vs 75%, so keep).

## What the package saved (replay of the same days; before charges)

| Period | Package: calls / Plan A / Plan B | Before the package (dead zone, no package): calls / Plan A / Plan B | Saved vs before (A / B) | No gates at all: calls / Plan A / Plan B | Saved vs no gates (A / B) |
|---|---|---|---|---|---|
| Today | 1 / -₹1,295 / -₹648 | 1 / -₹1,295 / -₹648 | ₹0 / ₹0 | 4 / -₹20,528 / -₹10,264 | +₹19,234 / +₹9,617 |
| Week to date | 13 / +₹48,568 / +₹21,803 | 18 / +₹75,327 / +₹30,002 | -₹26,759 / -₹8,198 | 22 / +₹58,046 / +₹21,362 | -₹9,479 / +₹442 |
| Month to date | 53 / +₹118,361 / +₹61,958 | 111 / +₹64,025 / +₹31,059 | +₹54,335 / +₹30,900 | 197 / -₹45,436 / -₹32,134 | +₹163,797 / +₹94,092 |
| Year to date | 56 / +₹129,031 / +₹68,114 | 117 / +₹72,287 / +₹36,010 | +₹56,743 / +₹32,104 | 205 / -₹44,321 / -₹30,756 | +₹173,351 / +₹98,870 |
| Package era (from 2026-12-28) | 13 / +₹48,568 / +₹21,803 | 18 / +₹75,327 / +₹30,002 | -₹26,759 / -₹8,198 | 22 / +₹58,046 / +₹21,362 | -₹9,479 / +₹442 |
| All history | 56 / +₹129,031 / +₹68,114 | 117 / +₹72,287 / +₹36,010 | +₹56,743 / +₹32,104 | 205 / -₹44,321 / -₹30,756 | +₹173,351 / +₹98,870 |

