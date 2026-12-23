# Daily report - Wed 23 Dec 2026 (flat NIFTY: low -0.55% at 10:31, high +0.17% at 14:29, closed -0.11%)

## 1. Result
One alert all day. 13:36 BLUESTARCO PE 1620 @ 22.05 (score 70.1, volume 1.02x, NIFTY -0.23%): stoploss, Plan A -2,860 (-19.8%), Plan B -1,430 (-19.8%). 0 alerts from 09:15 to 12:14.
The session was split: the run was cancelled at 12:14 (cause unknown; nobody on the GitHub side shows who) and the 09:25 backup run started a fresh session at 12:19. The end-of-day Telegram summary covers only 12:19-15:12; the morning session's 18 silent trades are in the journal but not in that message.

## 2. Silent winners (stock options, 46 silent trades: 17 reached T1, 19 profitable, Plan A -33,196)
- 09:42 LAURUSLABS CE (score 60) T2, A +8,474 | 09:45 TECHM PE (63) T2 +5,544 | 10:17 NAVINFLUOR CE (60) T2 +5,163 | 11:34 ADANIENT PE (66) T2 +3,325 | 11:52 ICICILIFE PE (60) T2 +3,265 | 14:32 ADANIENSOL PE (71.3) T2 +6,075.
- Why silent: all but ADANIENSOL scored 60-66, below 70. ADANIENSOL scored 71.3 but the NIFTY dead zone blocked it (a put needs NIFTY <= -0.2%, NIFTY was +0.14%).
- Calls the gates blocked at score 70+ and how their silent twins ended: ADANIENSOL PE +6,075, PHOENIXLTD CE +2,289, WAAREEENER PE +2,032, CIPLA CE +697, INDIGO PE -4,149; net +6,944 (A). On a flat NIFTY day the gate cost about 7k of silent profit. It also saved nothing here, because only one alert would have fired anyway.
- Index triggers (silent test, 10 rows): 2 reached T1 (FINNIFTY CE vwap_flip 14:11 +9,836; NIFTY PE vwap_flip 10:15 +1,065); the other 8 lost; total A -53,391, B -16,505. Rows come in pairs (vwap_flip and range_break on the same index at the same minute), so this is about 6 separate moves.

## 3. Losses and square-offs
- Alert BLUESTARCO PE: entered at the score threshold (70.1), volume only 1.02x, NIFTY flat (-0.23%), afternoon (13:36). Its silent twin at 12:53 (score 66.5) had already stopped out for -2,658 before the alert fired. Stop hit, no T1.
- Biggest silent losers: GLENMARK CE 13:16 -8,542, BIOCON CE 09:43 -6,900, FORCEMOT CE 12:35 -5,090, FORTIS CE 13:07 -4,960, PHOENIXLTD CE 10:48 -4,718, COFORGE CE 09:46 -4,617. All calls, entered while NIFTY was flat or down; no T1.
- By time (silent stocks): before 11:00: 14 trades, 5 T1, A -10,442; from 12:00: 29 trades, 10 T1, A -25,779. Puts 11 of 32 T1 (34%), calls 6 of 14 (43%).

## 4. Alert-timing check
No silent winner preceded the alert on the same stock. The one alert (BLUESTARCO) followed a silent loss on the same stock 43 minutes earlier and lost too (the "alert after the stock already tried and failed" pattern).

## 5. Missed calls
None reported. Data anomaly found: BOSCHLTD (AUTO) showed a day change of about -94.5% at 12:32 (-94.9% at 09:27), cost per lot Rs 2.35 million to 6.45 million, and scored 75-86. It was skipped as over budget (so no harm), but the same bad reading dragged the AUTO sector average to -7.0% (logged only). Looks like a price-adjustment or bad-previous-close glitch in the feed. Not tradeable, but a cheaper symbol with the same glitch could alert on fake momentum.

## 6. Bot health
Afternoon session (12:19-15:12): 109 scans, 197 symbols per scan. First scan 10.8 min, then average 70 s, slowest 160 s. 4,455 API calls, 425 rate-limit retries (high). 15-minute data 101 ok / 16 failed. Index regime readings 74. 0 data-check issues (729 of 729 rows clean).
Journal bug found and fixed: when a run restarts on the same day, the second run overwrote the first run's regime / scores / blocked / after-exit / daylimits files. Today's morning versions were recovered from the 12:14 journal commit and merged back (regime 149 rows, scores 195, blocked 11, after-exit 44, daylimits 249). The fix (second run only adds lines) is on the dev branch, together with the running-totals fix for a restarted day.

## 7. Recommendations
- Bug/coverage, built, waiting for your merge: cancel handler (closes positions, saves journal, sends "stopped early" summary); journal files no longer overwritten on a restarted day; running totals keep the earlier run's trades.
- Bug/coverage, needs your approval: data sanity guard, skip any symbol whose day change is beyond +/-25% (impossible for an F&O stock in a day) so a feed glitch cannot score or distort the sector average.
- Rule change for the meeting (lab-test first): what NIFTY range counts as a flat day; today it moved only -0.55% to +0.17%, and the dead zone plus day-move gate blocked 5 qualifying calls worth +6,944 silent.
- Process: find who cancelled the run (security log), tighten token access (see the earlier checklist).

## 8. Running agenda for Thursday 24 Dec
Package decision (criteria in PACKAGE-SHADOW-TRACKER.md, 23 Dec is shadow day 1 of 2); T1 +20% shadow; flat-day range for the dead zone; stale-volume data fix; protect/loss notes; index triggers (flat day: 2 of 10 T1, B -16.5k); data sanity guard; real-money checklist (still 1 of 4); cancel/restart robustness.

## 9. Patterns (ledger updated)
Contradicted: morning entries are better (today before 11:00: 5 of 14 T1, A -10,442; from 12:00: 10 of 29, A -25,779; both weak on a flat day). Replicated: entry at the score threshold with an unfavourable silent twin loses (BLUESTARCO). Replicated: index triggers fail on a flat day (2 of 10 T1), win only on trend days. New single-day: gates blocked calls net +6,944 on a flat day.

## 10. Package shadow comparison (shadow day 1)
Package alerts: 10:32 SRF PE 2480 (score 65.6, NIFTY -0.51%): no T1, stop, A -2,340, B -1,170 (B after charges -1,250).
Live rules: 13:36 BLUESTARCO PE: A -2,860, B -1,430 (after charges -1,510).
The package skipped BLUESTARCO (after 13:30; loser, B -1,430) and added SRF (loser, B -1,170). Both lose; the package loses 260 less on Plan B after charges (-1,250 vs -1,510). One trade each, so no signal.

## 11. Running totals (alerted trades, before charges)
| Period | Plan A | Plan B | Success |
|---|---|---|---|
| Today | -2,860 | -1,430 | 0% (0/1) |
| MTD | -100,365 (-2.3%) | -52,744 (-2.4%) | 38% (56/148) |
| YTD | -109,953 (-2.2%) | -60,008 (-2.5%) | 37% (60/163) |
Plan B after est. charges, since start: -68,194 (today -1,489 using the stored charge; the replay tables use a flat Rs 80 per alert, so they show -1,510).

## 12. Day-by-day: see DAY-BY-DAY-PL.md (23 Dec row added, note about the 12:14 cancel and 12:19 restart).
