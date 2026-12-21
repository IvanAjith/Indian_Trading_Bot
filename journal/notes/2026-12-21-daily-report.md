# Daily report - Mon 21 Dec 2026 (NIFTY bearish all day, -0.4% to -0.7%)

## 1. Result
9 alerts (all puts, stock). Plan A +Rs 1,695, Plan B -Rs 632 (before charges). 5 reached T1 (56%), 4 full stops.
- ADANIENT PE 09:24 (76) stop in 7 min, -5,574 (volume ratio 32x = stale volume, flat OI)
- WAAREEENER PE 09:45 T1 09:55 then stop at cost +1,334
- CUB PE 09:51 T1 10:02, T2 10:21 +5,650
- DRREDDY PE 10:02 T1 10:23, T2 +5,788
- SHREECEM PE 11:24 stop -3,160
- MAHABANK PE 12:04 stop -5,200 (gap 0.64%)
- PATANJALI PE 12:51 T1 14:08, T2 +3,827
- JIOFIN PE 12:59 T1 14:48 then square-off +1,293
- ASTRAL PE 13:58 stop -2,261 (gap 4.03%, first signal at 14:27, stop right after)
Day-limit notes: lock + protect fired 10:23 at A +5,079 (3 T1 hits, all 3 before 10:25). A peaked +7,196 at 11:02 and ended +1,695: the five alerts after the lock netted about -5,500. Loss note never fired (worst closed day-low -5,777 at 09:47 open+closed; closed loss -300 at the lock).
Total since go-live: 148 alerts A -89,354 / B -52,468; since the dead zone (16 Dec) 30 alerts A -14,526 / B -6,105, T1 15 of 30 (50%).

## 2. Silent winners (T1, below alert score or gate-blocked)
- MAHABANK PE 65.2 (10:09) T1 11:09, T2: +6,110. The alert came at 12:04 (score 71) and lost -5,200.
- SHREECEM PE 67.4 (10:18) T1 11:09, T2: +3,750. The alert at 11:24 lost -3,160.
- CUB PE 68.9 (09:46) +5,836 and WAAREEENER PE 69.2 (09:42): only 3-5 minutes before their alerts (fine).
- Gate-blocked calls that won on a bearish day: ACUTAAS CE +2,042 (T1), AUROPHARMA CE +2,228, SOLARINDS CE +3,645, BDL CE +4,471. HAL CE (09:40) lost -7,725. CROMPTON not verified. Net of the checked five: about +4,700, so the dead zone cost money today (but remember: 'call winners in a falling NIFTY' were stocks with their own strength: the agenda item "keep the good trades the gate blocks").
- Silent total: 57 trades, 24 reached T1 (42%), -4,171 (A).

## 3. Losers
- ADANIENT: volume 32.6x is a stale-volume artefact (flat OI) - quality flag candidate: score 76 came from volume that was not real. Stopped 7 minutes in.
- SHREECEM / MAHABANK: alerts that came AFTER the silent twin had already reached T1 and while the stock was extended; both stopped. Same pattern as before: alert follows the move.
- ASTRAL (13:58): afternoon entry, volume 0.7, stopped (gap 4% - the stop was not honoured near the level; caution at 14:27 came 14 minutes after).
- Square-offs: JIOFIN (+), COCHINSHIP, RECLTD silent.

## 4. Alert timing
2 of 9 alerts (SHREECEM, MAHABANK) came 14-115 minutes after a silent twin hit T1 and both lost. 2 more (WAAREEENER, CUB) 3-5 minutes after the silent twin, fine. The rest came first.

## 5. Missed calls
No friend/advisor call reported today. Blocked calls listed in item 2 (7 would-be call alerts on a bearish day, 6 flagged would_have_alerted).

## 6. Bot health
239 scans, 191 symbols/scan, first scan 4.1 min, avg 66 s (slowest 165 s). API calls 9,021, rate-limit retries 712. 15-min data 197 ok / 42 failed. 611 of 611 rows clean. No errors.

## 7. Recommendations
- Rule change (meeting 24 Dec, lab-tested): early_threshold_65 (before 11:00 score 65): out-of-sample +30,366 vs live over 37 alerts, adds 8 winners / 2 losers, drops 4 winners / avoids 4 losers. Today it would have added CUB(68.9), WAAREEENER(69.2 twin), MAHABANK(65.2) and SHREECEM(67.4) as morning alerts - all four T1 winners (silent twins above).
- Quality filters (replay only, today's out-of-sample): quality_vol_08 7 alerts +7,116 vs live 9 / +1,695 (drops ADANIENT-type stale volume). quality_vol_no_short_buildup 1 alert -5,574 (every put today is short_buildup, so it deleted all 5 winners): this confirms the 18 Dec caveat that the filter only works in call-friendly regimes; do not promote. quality_vol_morning_calls_or_strong_put 3 alerts -80.
- Bug/coverage: stale-volume guard (ADANIENT 32x volume with flat OI) is a data-quality fix candidate; needs approval (not built).
- Gap on ASTRAL stop 4.03% and ADANIENSOL 5.32%: the fill model logs the gap; moved-stop fills were not used here (stops at original SL).

## 8. Running agenda for Thursday 24 Dec
1. Decision ladder on new days only (dead zone since 16 Dec: 30 alerts, A -14,526 / B -6,105).
2. early_threshold_65 (new day supports it again: 4 morning silent winners).
3. Quality filters on new days (vol_08 holds; no_short_buildup fails on a bearish day).
4. ADANIENT-type stale volume guard.
5. Keep-the-good-trades-the-gate-blocks (bearish-day call winners).
6. Real-money checklist.
7. T1 +20% grid new-day column.

## 9. Patterns (vs PATTERN-LEDGER.md)
- Morning entries win more: alerted <11:00 T1 3 of 4 (75%) vs after 12:00 2 of 5 (40%): replicates.
- Silent winners are morning: 5 of 6 silent winners (T1) entered before 10:35: replicates.
- Short-buildup puts: 5 of 8 put alerts reached T1 today (63%) vs the ledger's 21% history: contradicted on a strongly bearish day (regime-dependent, as flagged).
- Weak-volume (<0.8): ASTRAL 0.7 stop, SHREECEM 0.47 stop; but CUB 0.87, JIOFIN 0.86 won: mixed (2 of 5 losers below 0.8 = replicates weakly).
- Silent twin after the move loses: SHREECEM, MAHABANK: replicates.
