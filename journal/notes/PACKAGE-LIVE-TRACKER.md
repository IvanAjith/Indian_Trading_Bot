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

## Sessions
(append one row per session: date | alerts | T1 | Plan A | Plan B | replay Plan B | note)
| 2026-12-28 | 0 | 0 | 0 | 0 | 0 (old rules also 0) | flat day, NIFTY -0.34% to +0.3%; 4 gated signals, 11 of 23 silent trades reached T1 and all were gated out |
