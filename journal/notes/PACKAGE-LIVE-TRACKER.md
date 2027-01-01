# Package live tracker (from Mon 28 Dec 2026)

Decision: 24 Dec 2026 meeting, user: "promote the full package ... start everything with the package now". Release tag 2026-12-28-package (code: package_rules.py, config.PACKAGE_LIVE).

Rules (stocks only unless noted): alert score 65 before 11:00 (70 after; indexes 70); volume 0.8-10x the 20-day average; no alerts from 13:30 (all alerts and heads-ups; silent index tests run to 14:45, silent tracking to 14:55); entry premium >= Rs 5; a stock put needs NIFTY <= -0.5% (calls keep the 0.2% dead zone). Stop ~20%, T1 +15%, T2 +30%, T3 +50% unchanged. Existing gates unchanged. Blocked signals are logged in blocked-<date>.jsonl with reasons pkg_volume, pkg_put_nifty, pkg_min_premium and tracked silently.

Baseline (replay before charges, 21 sessions to 24 Dec): live rules before the package 99 alerts T1 47% Plan B +6,008 (+0.5%); package 43 alerts T1 74% Plan B +46,310 (+7.8%) - chosen in-sample, so judge on new days.

10-session check (the lab prints it nightly under 'Package check'): Plan B after charges above the pre-package replay; return >= 3%; T1 >= 50%. Revisit if Plan B is more than Rs 3,000 below the replay or two weeks lose.

Open: +-25% day-change guard (BOSCHLTD -94% on 23 Dec) - not yet decided; confirm at the next meeting.

## NIFTY index alerts (user decision, 24 Dec 2026)
Question: why no NIFTY CE/PE calls? Finding: the index score comes from the daily RSI/EMA trend (bias CE all month, RSI 55-72; never PE as it would need RSI <= 45), volume is fixed at 1.0 for indexes, so scores sit at 60-69; only 6 NIFTY alerts since 26 Nov (all CE, last 8 Dec), none on the bearish days 23-24 Dec.
Decision: change NOTHING now. Let the package run 1-2 weeks while the silent intraday index triggers (prev_level_break, range_break, vwap_flip) keep logging, and watch NIFTY's intraday direction alongside. At the weekly meeting after that (1 Jan or the next one) decide how to pull off proper NIFTY calls (candidate: vwap_flip as a live alert, calls/puts decided by NIFTY's own day move). Evidence so far (to 24 Dec, NIFTY only, Plan B): vwap_flip puts +1,979 / calls +619; prev_level_break puts -1,180 / calls +1,256; range_break puts -1,403 / calls +1,194; all indexes T1: prev_level 66%, vwap_flip 61%, range_break 48%.
Agenda item for the meeting: NIFTY alerts - trigger choice, side rule, lots (3), budget.

## Next-expiry idea (user, 28 Dec 2026) - agenda for the weekly meeting
Idea: when the stock-option monthly expiry is 0-3 days away (29 Dec this month), use the NEXT month's contract (Jan) so the premium is not a penny and more signals are tradable. Facts: the bot always picks the nearest expiry (angelone_provider._pick_near_atm); the issue only touches the last 2-3 sessions of each series (after 29 Dec the nearest expiry is Jan, 28 days out). Data so far (stock rows with days-to-expiry logged from ~9 Dec): dte 0-1: 22 rows, T1 50%, avg entry Rs 16.55, 8 of 22 under Rs 5; dte 5-9: 214 rows, T1 44%, avg Rs 48, 61 under Rs 5; dte 10-19: 294 rows, T1 35%, avg Rs 57. No evidence yet that near-expiry rows do worse; no next-month price paths are recorded, so it cannot be replayed. Trade-offs: higher premium and fewer penny stops, but a bigger cost per lot (Rs 20,000 budget blocks more), lower delta so T1 +15% needs a bigger underlying move, thinner next-month liquidity (paper fills assume LTP +1% slippage). DECISION (user, 28 Dec): keep the live rules as they are and run the shadow test. BUILT 28 Dec (config.NEXT_EXPIRY_SHADOW_DAYS = 3, journal variant 'next_expiry', read with weekly_review.load(dir, next_expiry=True), lab section 'Next-expiry test'; active from the first session after the merge). Judge at the meeting after ~20 samples; the tests cover the last 3 sessions of each series, so the next full set is 25-27 Jan 2027 (29 Dec is the last December session). Original proposal: shadow-only (silent twin at next expiry on the last 3 sessions of the series) from the January series, decide at the meeting after ~20 samples.

## UPDATE 29 Dec 2026: next-expiry roll is now LIVE (user decision)
After the TATACONSUM / AMBUJACEM expiry-day alerts the user decided: keep it live from the next session, together with the package. Stock options within 2 calendar days of the monthly expiry (the Monday and the Tuesday expiry day) use the NEXT month's contracts for scanning, scoring and alerts (config.NEXT_EXPIRY_ROLL_DAYS = 2; angelone_provider._pick_near_atm; indexes unchanged). Because 29 Dec was the December expiry, 30 Dec is already the January series, so the first day it changes anything is Mon 25 Jan 2027. The silent shadow test is off (NEXT_EXPIRY_SHADOW_DAYS = 0). Also live: stale-contract guard (no alert on a contract that has not traded today). Watch on 25-27 Jan: premiums, how many alerts, cost per lot against the Rs 20,000 budget (next month costs more per lot), and T1 rate.

## User's success test (31 Dec 2026)
After the 30 Dec check showed Plan B Rs 7,793 (after charges) below the old-rules replay, the user said the gap does not matter as long as every WEEK is positive after brokerage and charges, with fewer, better-quality calls. The pack (2027-01-01-WEEKLY-MEETING-PACK-DRAFT.md) therefore treats a negative Plan B week after charges as the revisit trigger, and shows both numbers. To be confirmed at the meeting.

## Sessions
(append one row per session: date | alerts | T1 | Plan A | Plan B | replay Plan B | note)
| 2026-12-28 | 0 | 0 | 0 | 0 | 0 (old rules also 0) | flat day, NIFTY -0.34% to +0.3%; 4 gated signals, 11 of 23 silent trades reached T1 and all were gated out |
| 2026-12-29 | 2 | 1 | +239 | +495 | +495 (old rules identical) | expiry day, NIFTY -0.69%; TATACONSUM T1 spike, AMBUJACEM stale-contract loss (guard merged after the session) |
| 2026-12-30 | 10 | 8 | +49,624 | +21,956 | old rules replay (3 days) +30,649 vs package +22,451 | NIFTY +0.75 -> -0.76; 8 put alerts 12:49-13:25; revisit trigger met (B below the replay by more than Rs 3,000); realistic Rs 50k Plan B +12,815 |
| 2026-12-31 | 1 | 0 | -1,295 | -648 | old rules identical (1 alert, same loss) | flat day, NIFTY +0.22 at alert; dead zone blocked 6 puts worth about -Rs 30,000 A; week to date B +21,803 (positive after charges) |
| 2027-01-01 | 0 | 0 | 0 | 0 | old rules also 0 | flat day (NIFTY -0.5% open to -0.05%); 13 blocks incl. DELHIVERY winner blocked by dead zone; week to date B +21,803; tape file working |
