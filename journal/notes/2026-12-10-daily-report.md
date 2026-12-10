# Daily report - Thursday 10 Dec 2026

## 1. Result per alert (5 alerts, all puts; NIFTY -0.87% by the close)
Day: Plan A -Rs 7,607, Plan B -Rs 3,804. 0 of 5 reached T1.
| Alert | Entry | Exit | Plan A | Note |
|---|---|---|---|---|
| SAIL 152.5 PE (score 86) | 09:36 | 10:45 stop | -7,050 | caution at 09:49 (-8%), dipped 15% by 10:12 |
| JSWENERGY 480 PE | 11:29 | square-off | +1,978 | no T1 |
| UJJIVANSFB 52 PE | 12:48 | square-off | -2,400 | caution 12:54 |
| VMM 85 PE | 12:51 | square-off | +1,552 | no T1 |
| SUPREMEIND 3050 PE | 14:06 | square-off | -1,687 | caution 14:48 |
## 2. Silent winners (5 reached T1)
RELIANCE PE 13:50 +5,200; SUPREMEIND PE 12:55 +4,583; VMM PE 11:20 +3,734; JSWENERGY PE 10:49 +3,139; ZYDUSLIFE CE 10:19 +3,038. Four of five were puts on a NIFTY-down day. Silent set: 26 trades, 10 profit / 16 loss, -Rs 42,384.
## 3. Losers
SAIL (stop, -7,050) is the whole day's loss: score 86 at 09:36, NIFTY only -0.06% at entry, sector (metals) -0.95%. UJJIVANSFB and SUPREMEIND small square-off losses.
## 4. Alert timing (fourth day in a row)
Three stocks were tracked silently 40-90 minutes before they alerted, and the silent entry reached T1 while the later alert did not: JSWENERGY 10:49 (silent, T1) vs 11:29 (alert, no T1); VMM 11:20 vs 12:51; SUPREMEIND 12:55 vs 14:06. The score reaches 70 after much of the move is done.
## 5. Missed calls
- NIFTY 15 Dec 26000 PE (user chart: about 190 at 12:15 to 311.75): no alert (daily trend bullish) and no silent trade (regime trades off). NIFTY regime was BEARISH in 46 of 55 readings, first 09:57; day -0.87%.
- Gate: BDL CE, PIDILITIND CE and SAIL PE (earlier, NIFTY +0.1%) were blocked; lab: lifting the gate would have cost -15,470 vs live -7,607, so the gate saved about Rs 7,863 today.
- Over budget: TECHM (Rs 26,400 per lot).
## 6. Bot health / checks
253 scans, 287 of 287 rows clean. dte tags present (19 days). Cautions on 3 alerts; underlying-read version not in today's run (merged after the start). Caution replay, Plan B: SAIL exit at caution would have saved Rs 1,903, UJJIVANSFB cost Rs 1,085, SUPREMEIND cost Rs 346; net +Rs 472 (neutral).
Limits: Plan B open-marks low -5,858 and Plan A -11,717 at 14:17, both past the loss limits, then the day finished A -7,607 / B -3,804. Old rule (open marks) would have sent loss notes around 14:17 (please confirm); the closed-trades-only rule would not have (A closed loss -7,050 only). Profit lock never reached (high +564 at 09:42).
## 7. Recommendations
- Rule ideas for 11 Dec (lab only): index intraday trigger alerts (see section below), alert earlier when a stock's whole sector and NIFTY agree (silent early entries beat later alerts for four days), flat zone for the NIFTY gate.
- Time tilt / morning window are not supported today (morning_window_10_11 would have removed every alert).
## 8. Running agenda for 11 Dec
Index trigger alerts; early entries vs score-70 timing; caution keep/tighten/drop (net +472 today, mixed); closed-only loss limit; 13:00 cutoff (would have dropped SUPREMEIND, +1,687 saved); gate scoreboard; Plan B capital (peak Rs 53,311).
## 9. Patterns learned
- On a NIFTY-down day all five alerts were puts and none reached T1, while four silent puts did: the alerts came late.
- Early high-score alert (SAIL 86) lost: the gate passed on -0.06%, a flat NIFTY.
- All three bearish index triggers fired on NIFTY at 10:18-10:29 and 12:50, hours before the late put spike, without tuning (written before today's data).
