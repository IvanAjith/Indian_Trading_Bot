# Daily report - Thu 24 Dec 2026 (NIFTY bearish: -0.35% at open, -1.02% low at 13:33, -1.00% close)

## 1. Result
8 alerts (all stock puts), Plan A -16,882 (-13.3%), Plan B -7,446 (-11.7%), before charges. 2 reached T1 (25%), 3 profitable. Peak capital A 46,324 / B 23,162.
- 09:24 BOSCHLTD PE 3040 @6.85 (75.5): square-off -140 | 09:29 SAGILITY PE 41 @0.56 (70.2): stop -2,640 (premium under Rs 1)
- 09:49 UNITDSPR PE (71.2): T1, cost stop +1,048 | 10:33 ASTRAL PE (71.7): T1, cost stop +676
- 10:58 PAYTM PE (70.0): stop -8,671 (-30.8%, gap) | 11:13 ADANIGREEN PE (70.0): stop -4,896 | 11:37 SHREECEM PE (70.9): stop -2,496 | 13:28 BHARTIARTL PE (70.0): square-off +238

## 2. Silent winners (31 silent stock trades: 12 reached T1, 12 profitable, Plan A -13,937)
YESBANK CE 12:30 (60) T2 +7,775 | TECHM PE 09:33 (63) T2 +4,116 | UNITDSPR PE 09:47 (60) T2 +3,560 | PAGEIND PE 10:50 (61) T2 +3,536 | BHARTIARTL PE 09:49 (64) T2 +3,045. Silent because scores 60-64 (below 70). Index triggers: 10 rows, 6 reached T1, A -3,909, B +2,876 (NIFTY PE 10:16 +4,248; BANKNIFTY CE 10:49 +8,728; BANKNIFTY/FINNIFTY puts at 10:27 and 10:59 lost).
Gate check: the dead zone blocked 1 signal today (BOSCHLTD, over budget anyway). Today the gates were not the issue.

## 3. Losses
- PAYTM 10:58 -8,671 (30.8% loss, gapped through the stop): alerted 17 minutes AFTER its own silent twin (10:41, score 68.7) had already run to T1.
- SHREECEM 11:37 stop: its silent twin at 10:50 (67.5) had reached T2. ADANIGREEN 11:13 stop (volume 0.71x; silent twin 10:52 also lost -5,868).
- SAGILITY: Rs 0.56 premium (12,000-share lots), stop -19.3% on a Rs 2,640 loss: penny premium.
- Silent losers: ADANIGREEN -5,868, DATAPATTNS CE -5,172, FORCEMOT CE -5,108, COROMANDEL CE -4,692, ATHERENERG CE -4,590 (calls on a -1% NIFTY day: 2 of 10 calls reached T1; puts 10 of 21).

## 4. Alert-timing check (the recurring issue)
Yes, again: PAYTM and SHREECEM silent twins (68.7, 67.5 before 11:00) won; the alerts at 70.0 and 70.9 came 17 and 47 minutes later and lost. This is what the early-65 rule fixes.

## 5. Missed calls
None reported. BOSCHLTD: today it traded normally (premium 6.85, lot 500, volume 3.4x), so the -94% day change seen on 23 Dec was most likely a one-day corporate-action price adjustment (the old price level was about 10x higher), not random bad data. A +/-25% day-change guard would still have blocked that day safely.

## 6. Bot health
282 scans, 190 symbols per scan, first scan 2.7 min (back to normal; 23 Dec 10.8 min), average 56 s, slowest 175 s. 8,713 API calls, 567 rate-limit retries (high). 15-minute data 198 ok / 33 failed. Index readings 161. 0 data-check issues (768 of 768 rows clean). The cancel handler, journal-append fix and running-totals fix are on main (PR #76) and ran today with no problems visible.

## 7. Recommendations
- Rule change for the meeting: promote package_final_22dec (see WEEKLY-MEETING-PACK 24 Dec).
- Bug/coverage: add the +/-25% day-change guard (BOSCHLTD split-day case) - needs approval.
- Data-only: nothing new.

## 8. Agenda for the meeting
Held today (24 Dec): see 2026-12-24-WEEKLY-MEETING-PACK.md.

## 9. Patterns (ledger updated)
Replicated (strongly): alert after its own silent twin already moved loses (PAYTM, SHREECEM, ADANIGREEN, again). Replicated: near-threshold scores (70.0-70.9) lose, 5 of 6 alerts stopped. Replicated: penny/low premium weak (SAGILITY). Single day: calls on a strongly bearish day lose (2 of 10 T1).

## 10. Package shadow comparison (shadow day 2)
Package alerts: 09:49 UNITDSPR (71.2) T1 +1,048 | 10:33 ASTRAL (71.7) T1 +676 | 10:41 PAYTM (68.7, early 65 rule) T1 +1,986 | 10:50 SHREECEM (67.5) T2 +2,362. 4 alerts, 4 reached T1, Plan A +6,072 (10.3%), Plan B +4,959 (16.8%), B after charges +4,639.
Live rules: 8 alerts, 2 T1, A -16,881, B -7,446 (after charges -8,086).
Package skipped 6 live alerts (5 losers -9,422 B, 1 small winner +119): BOSCHLTD (NIFTY only -0.35%, put needs <= -0.5), SAGILITY (premium under Rs 5), PAYTM 10:58 and SHREECEM 11:37 (replaced by the earlier alerts), ADANIGREEN (volume 0.71x), BHARTIARTL (volume 0.7x).

## 11. Running totals
Today A -16,882 (-13.3%) / B -7,446 (-11.7%), success 25% (2/8). MTD A -117,246 (-2.6%) / B -60,190 (-2.7%), 37% (58/156). YTD A -126,835 (-2.5%) / B -67,455 (-2.7%), 36% (62/171).

## 12. Day-by-day: see DAY-BY-DAY-PL.md (24 Dec row added).
