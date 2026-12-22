# Daily report - Tue 22 Dec 2026 (NIFTY bearish, low -1.19% ~12:43, bounced to -0.57% by 14:36)

## 1. Result
14 alerts, all stock puts. Plan A -17,739 (-7.5%), Plan B -6,111 (-5.1%), before charges. 7 reached T1 (50%) but 6 of those 7 then stopped at cost for about +900 each (only SUZLON reached T2, +2,286); 6 full stops + 1 square-off lost -25,596.
- 09:42 WAAREEENER T1 10:04, cost stop +1,068 | 10:23 SUZLON T1 10:32, T2 +2,286
- 11:16 ADANIENSOL stop -8,235 (2.8% gap) | 11:38 SBICARD +952 | 11:42 VMM +873 | 12:02 JIOFIN +1,058
- 12:21 MAHABANK square-off -910 | 12:31 COCHINSHIP +760
- 12:37 ASHOKLEY stop -4,400 | 12:40 PREMIERENE -2,808 | 12:43 COLPAL -2,899 (8 min) | 13:11 RVNL -2,965 | 13:57 KARURVYSYA -3,379 | 14:36 CUB +860
Day-limit notes: A_lock 12:18 (A +5,001, 2 T1), protect 12:20 (A +5,998, 3 T1), B_lock 12:37. A (open+closed) peaked +13,141 at 12:43 with 8 positions open, then fell to -13,628 by 13:46 (loss-open notes 13:28/13:33, closed-loss note 13:46 at A closed -14,111; B closed-loss 15:02). Peak-to-end swing about 30.9k. Taking the protect note at 12:20 (+5,998) would have ended the day +23.7k better (+5,998 vs the actual -17,739), the 21 Dec protect (10:23, +5,079) would have been +3.4k better: 2 days, both favour exiting at the note, but only 2 days.

## 2. Silent winners
- Index triggers: 12 silent trades, 11 reached T1, 9 reached T3, Plan A +105,419 / B +19,370. Bearish range_break/vwap_flip/prev_level_break on NIFTY (3), BANKNIFTY (3), FINNIFTY (3) all T1 (entries 10:02-11:21); bullish afternoon triggers (13:51-13:57): BANKNIFTY CE and FINNIFTY CE T1 (time exit), NIFTY CE stopped -1,108. 
- Stock silent: ADANIENSOL PE 68.2 (10:36) +6,210 T1/T2 - the ALERT 40 minutes later (11:16, score 70) lost -8,235; KARURVYSYA PE 65.7 (11:10) +4,402 T2 (alert came 13:57 and lost -3,379); LICHSGFIN PE 65.4 T1 +1,100; gate-blocked calls: LAURUSLABS CE 76 (10:32, NIFTY -0.54) +2,380 T1, FORCEMOT CE 70.6 (13:37, NIFTY -0.89) +7,171 T1/T2 in 11 minutes. 
- Silent totals: 69 trades, 41 T1, +107,385 (index +105,419; the 57 stock trades about +1,965).

## 3. Losers
- ADANIENSOL 11:16 (stop at -21.9%, gap 2.78%): silent twin had already reached T2 at 11:14 (alert after the move, same pattern as SHREECEM/MAHABANK on 21 Dec).
- Four alerted puts entered when NIFTY was -1.1% to -1.2% (ASHOKLEY 12:37, PREMIERENE 12:40, COLPAL 12:43, RVNL 13:11): 4 of 4 stopped (-13,072) within 8-48 minutes as NIFTY bounced from -1.19% to -0.57%. Chasing an exhausted index move. History: only 6 alerted puts ever at NIFTY <= -1.0 (1 T1), 4 of them today: one-day evidence.
- KARURVYSYA 13:57 stop -3,379 (alert after the 11:10 silent winner had finished at T2). MAHABANK 12:21 weak volume 0.68, square-off -910.
- 6 cost-stops after T1: gaps 2.66% (WAAREEENER), 4.93% (VMM), 2.47% (JIOFIN), 0.7%, 1.67% etc. The paper model fills those at cost (17 Dec decision); a real broker stop would likely slip.

## 4. Alert timing
Alerts lagged the silent twin by: ADANIENSOL 40 min (silent won, alert lost), KARURVYSYA 167 min (silent won T2, alert lost), others 0-3 min (WAAREEENER, SUZLON, COCHINSHIP within minutes). 2 of 14 alerts came after the move and lost: -11,614.

## 5. Missed calls
None reported. Dead zone blocked 3 call alerts (LAURUSLABS 10:32, FORCEMOT 13:37 + one more): the two checked netted +9,551 as T1/T2 winners (calls on a falling NIFTY, strong stocks): same "keep the good blocked trades" agenda item.

## 6. Bot health
244 scans, 190 symbols/scan, first 2.6 min, avg 67 s (slowest 230 s), API 9,291, rate-limit retries 592. 15-min data 235 ok / 22 failed. 682 of 682 rows clean. No errors.

## 7. Recommendations (meeting Thu 24 Dec)
Rule changes (lab-tested, decided Thursday; one per week):
- early_threshold_65: new days 21-22 Dec combined out-of-sample: live 49 alerts -55,133 vs with the rule 51 alerts -15,402 (+39.7k); drops 5 winners avoids 5 losers adds 9 winners 3 losers.
- quality_vol_08 (volume >= 0.8): 22 Dec 15 vs 23 alerts, -3,517 vs -16,044 (+12.5k), dropped 2 winners, avoided 6 losers; 21 Dec +5.4k: holds on two new days. quality_vol_no_short_buildup fails (deletes the puts: 2 of 23 alerts left); quality_vol_morning_calls_or_strong_put -11,574 vs live -16,044: weak.
- morning_window_10_11 (alerts only 10:00-10:59): +39,354 out-of-sample on 13 alerts (30 losers avoided, 31 winners dropped) - a hint only, 'too few alerts'; nightly flags it best at +44,464.
- NEW candidate idea (not built): alert gate for puts entered when NIFTY is already <= -1.0% (4 of 4 stopped today); 6 sample alerts ever, not testable yet.
- Index triggers: promote NIFTY triggers to ALERTS? Cumulative since 11 Dec (8 sessions): 63 trades, 36 reached T1 (57%), Plan A +128,238 / B +38,805; NIFTY only 22 trades, 13 T1, A +23,804 / B +4,571. Concentrated: 22 Dec +105k, 18 Dec +59k, 16 Dec +36k, 15 Dec -54k, 17 Dec -18k: a trend-day edge, high variance. Note BANKNIFTY/FINNIFTY cost 13-18k per lot (3 lots = 40-54k) so a 50k account cannot trade them as Plan A: only NIFTY (2.5-3.5k per lot) is tradeable.
Bug/coverage fix: stale-volume guard needs approval (no stale readings today: 0 alerts above 10x); volume logging pending your OK.

## 8. Running agenda Thu 24 Dec
Ladder on new days; early_threshold_65 (+39.7k on 2 new days); quality_vol_08; stale-volume data fix; index triggers as NIFTY alerts (needs a decision rule: bearish trend day + NIFTY at >=0.5% down?); protect-note behaviour (exit at the note: 2 of 2 days better); NIFTY <= -1.0 chase; alert-after-the-move (ADANIENSOL, KARURVYSYA); real-money checklist; keep-the-good-blocked-calls item (LAURUSLABS, FORCEMOT).

## 9. Patterns (vs PATTERN-LEDGER.md)
- Morning replicated: alerts before 11:00 2 of 2 T1 (+3,354); 11:00-13:00 alerts 4 of 9 T1 -15,609; after 13:00 1 of 3 T1 -5,483. Silent winners <11:00 2 of 3.
- Alert-after-the-move loses: replicated again (ADANIENSOL, KARURVYSYA) - 4 of 4 over two days.
- Short-buildup puts: 9 of 14 alerts (T1 50%) on a bearish day: contradicted again (regime dependent).
- Weak volume < 0.8: 6 of the 8 losers' volume mostly < 0.8 or marginal (MAHABANK 0.68, COLPAL 0.68, RVNL 0.78, KARURVYSYA 0.66, COCHINSHIP 0.5 won): mixed.
- NEW (single day): puts at NIFTY <= -1.0% chased the exhaustion.
- NEW (8 sessions): index triggers win big on trend days, lose on chop (15 and 17 Dec).
