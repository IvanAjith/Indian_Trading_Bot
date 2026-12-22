# Weekly meeting pack - Fri 18 Dec 2026 (centre: cumulative profit per decision)
## 1. Learned (rolling 2 weeks, 7-18 Dec)
Actual weeks (A/B): 30 Nov-4 Dec 42 alerts -7,288/-12,534; 7-11 Dec 42 alerts (19 T1) +25,208/+15,306; 14-18 Dec 47 alerts (15 T1) -88,362/-42,551. Cumulative actual 139 alerts: A -91,049, B -51,835. 18 Dec: 11 alerts, 8 T1, A +15,671, B +7,983 (best day since 11 Dec).
Ladder (replay, all 17 days, A/B): S0 -83,076/-45,430 (144 alerts) -> +strict NIFTY gate -37,110/-17,805 (109) -> +dead zone 0.2% +32,746/+21,627 (67). New-day effect: strict gate since 7 Dec -330 A / +1,440 B (101 -> 88 alerts); dead zone since 16 Dec 0 (identical alerts 16, 17, 18 Dec). Since go-live replay: stage 2 since 7 Dec -66,215/-28,039 (88 alerts); stage 3 since 16 Dec -16,221/-5,473 (21 alerts) = actual.
## 2. Winners vs losers (18 Dec)
Bullish day (NIFTY -0.41% early -> +0.52%); 10 of 11 alerts were calls. Winners: stock moved +0.9..+7.3% with the trade at entry. Losers: BIOCON (stock +0.9%, full stop -7,400), MCX CE 12:39 and LUPIN CE 14:40 (both square-off, -4,716 / -1,904).
## 3. Silent
54 silent trades 32 profit / 22 loss +76,719 (before charges) vs alerts +15,671. 8 alerted stocks had an earlier silent twin: BIOCON (silent 09:54 +8,975 -> alert 11:21 -7,400) and LUPIN (silent 09:35 +2,078 -> alert 14:40 -1,904) were worse as alerts; ALKEM, ANANDRATHI, CIPLA, BSE, YESBANK, SUNPHARMA similar or better. Pattern mixed today.
Blocked: 10 (all dead zone); ones that would have alerted netted -2,281 A (gate saved a little).
## 4. Recommendations
No new live signal change this week (do-nothing recommended): none of the candidates beats stage 3 on new days (since 16 Dec, A): no_chop_day -27,668 (11 alerts) vs stage 3 -16,221 (21); no_chase -21,409 (16); no_alert_after_13 -15,582 (17); morning_window_10_11 -2,156 (4 alerts); early_threshold_65 +4,446 (21) but -24,093 all days.
Shadow T1 +20% (grid, 64 alerts live rules): live B +16,580 / A +29,311 (T1 41%, one stop wipes 1.25 wins); T1 +20% B +16,490 / A +41,804 (T1 31%, wipes 0.99); since 16 Dec A -14,120 vs -15,812, B -6,914 vs -8,286. T1 +25% and stop 15%/T1 +20% worse. Re-judge next Friday.
Protect note fired 11:27 (A +8,719, B +3,555, 5 open): day ended A +15,671, B +7,983 (gave up ~7k A on a trend day; saved on 9 Dec). Loss note never fired. Stop-fill (first day): gaps logged ANANDRATHI 3.05%, KALYANKJIL 1.4%, ALKEM 0.29%, BIOCON full stop 0.33%; worth ~+640 A vs the old fill.
## 5. Earlier decisions
Strict gate: new-day effect ~0 (not proven). Dead zone: still identical to strict on 3 live days (untested on a flat day). Time rules: mixed. Tight stops: contradicted (more stops). Stock-strength override of the gate: negative over all days. Sector: no edge. Pause after loss limit: rejected by user. Silent-twin pattern: mixed (2 of 8 today).
## 6. Combinations for next session
Stage 3 + T1 +20% in shadow (nightly grid is live from 18 Dec evening). Nothing else promoted.
## 7. Money
Actual per alert A -655, B -373; average losing alert B -2,149 (A -4,298), average T1 win B ~+2,333. Weekly (A/B): -7,288/-12,534, +25,208/+15,306, -88,362/-42,551. Stage 3 replay by week: 15 alerts +14,473/+7,205; 25 alerts +50,023/+28,388; 26 alerts -39,090/-15,881. No positive month projection is supported; range from the two live weeks is about +15k to -43k per week on Plan B.
Real-money checklist: 1 of 4 measured met (win 47%, T1 38%); 2 weeks, 89 alerts since 7 Dec; Plan B positive 1 of 2 weeks; worst week -45,986 (after charges).
## 8. Decisions
1 live change this week: none (recommended) vs T1 +20% live vs morning window. 2 Dead zone stays 0.2% until a flat day is seen. 3 Notes unchanged. 4 Real money Feb/Mar stays on hold. 5 Next meeting Fri 25 Dec: NSE is closed that day (last session Thu 24 Dec).

## MEETING OUTCOME (user, 18 Dec): keep the live rules as they are this week
Decision 1: NO new live change (strict NIFTY gate + dead zone 0.2%, score 70, no time rule, T1 +15% / stop 20% unchanged). Release tag stays 2026-12-16-dead-zone; moved-stop fill at stop level (17 Dec) stays.
Shadow/logging continues: T1 +20% risk/reward grid (nightly, since-16-Dec column is the fair test), dead zone on a flat day, whipsaw filter, morning window, no-chase, stop-gap log, score trail, daily-limit log, caution/giveback/protect notes.
Decisions 2-4 as recommended: dead zone stays 0.2% until it sees a flat day; loss/protect notes unchanged; real money stays on hold (Feb/Mar, checklist 1 of 4 measured).
Next meeting: Fri 25 Dec (NSE normally closed; last session Thu 24 Dec) - to confirm with the user. Agenda: ladder update on new days only, T1 +20% new-day result (needs more than 21 alerts), dead zone on a flat day, silent-twin pattern, keep-the-good-trades item, real-money checklist, and note that T1 +20% would fail the T1>=35% checklist test (31%) so the checklist would need rewriting if promoted.

## Addendum (user, 18 Dec): patterns and a fewer-but-better filter -> see 2026-12-18-PATTERNS-QUALITY-FILTER.md; 3 quality candidates added to the lab (replay only). Agenda 25 Dec: judge them on new days.

## Meeting date (user, 18 Dec): the next weekly meeting is THURSDAY 24 Dec 2026 (Fri 25 Dec is an NSE holiday). Normal Friday otherwise. Quality-filter lab candidates merged (replay only).

## Agenda addition (21 Dec): stale-volume guard priced (see 2026-12-21-STALE-VOLUME-GUARD-PRICED.md); data-path fix awaits approval at the Thursday 24 Dec meeting.

## 22 Dec: package of tweaks vs live (see 2026-12-22-PACKAGE-OF-TWEAKS-VS-LIVE.md): replay 19 days A +16,702 (0.7%) -> +42,049 (2.7%), B +14,884 (1.2%) -> +27,996 (3.8%); worse on 26 Nov-10 Dec, better since. Decision for 24 Dec: promote the package (one change per week rule: ask the user if three small tweaks count as one).

## 22 Dec: stop/target ratio on the package (2026-12-22-STOP-TARGET-RATIO-ON-PACKAGE.md): keep the stop at 20%, raise T1 to +20%: Plan B 6.1% -> 6.8%, wipes 1.28 -> 0.93 (replay). Decision at 24 Dec meeting.

## 22 Dec: FULL SEARCH done (2026-12-22-FULL-SEARCH-FINAL-PACKAGE.md). Proposed for 24 Dec: package_final_22dec (early 65 + volume 0.8-10x + no alerts from 13:30 + premium >= 5 + puts need NIFTY <= -0.5). Replay Plan B 1.2% -> 7.7%, Plan A 0.7% -> 6.7%; bootstrap 97%; automatic searches do not generalise (state this).
