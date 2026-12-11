# Gate options and time rules replayed on all usable data (30 Nov - 11 Dec, 294 rows, 10 days) - run during the 11 Dec meeting
Replay uses the rule lab's own alert logic (score 70, one alert per stock per day, over-budget skip, day-move gate). IN-SAMPLE except 7-11 Dec for rules proposed on 4 Dec. Helper script saved alongside.

## Gate options (no time rule), Plan A / Plan B
| Gate | Alerts | Win % | T1 % | Plan A | Plan B | 30 Nov-4 Dec A | 7-11 Dec A |
|---|---|---|---|---|---|---|---|
| Strict (live) | 60 | 55 | 43 | +43,392 | +22,569 | +21,245 | +22,147 |
| Flat 0.1% | 63 | 54 | 43 | +37,934 | +18,385 | +14,675 | +23,259 |
| Flat 0.2% | 70 | 51 | 40 | +17,650 | +6,902 | -13,881 | +31,531 |
| Flat 0.3% | 76 | 50 | 38 | +12,120 | +2,896 | -19,411 | +31,531 |
| No gate | 85 | 48 | 38 | +11,491 | +788 | -17,384 | +28,876 |
Strict is best over all days and in the first period; wider flat zones win only in 7-11 Dec.

## Time rules with the strict gate (all days)
| Rule | Alerts | Win % | T1 % | Plan A | Plan B |
|---|---|---|---|---|---|
| none (live) | 60 | 55 | 43 | +43,392 | +22,569 |
| before 11:00 | 18 | 78 | 78 | +54,690 | +25,004 |
| before 11:30 | 21 | 81 | 76 | +68,153 | +29,666 |
| before 12:00 | 27 | 70 | 63 | +52,272 | +21,331 |
| before 12:30 | 33 | 67 | 58 | +54,703 | +22,670 |
| before 13:00 | 43 | 63 | 49 | +48,608 | +20,787 |
| before 14:00 | 52 | 56 | 44 | +35,299 | +17,436 |
| skip 11:00-12:59 | 35 | 57 | 54 | +49,474 | +26,786 |
| skip 11:30-12:59 | 38 | 61 | 55 | +62,937 | +31,448 |
| from 10:00 | 57 | 54 | 42 | +42,839 | +21,148 |
Tilts: +3/-3 A +60,910 B +31,051 (41 alerts); +5/-5 A +52,322 B +21,521; +8/-8 loses in 7-11 Dec (A -24,140).
Live alerts by half hour (T1/alerts): 09:30-11:30 18 alerts, 14 T1 (A +68k); 11:30-13:00 22 alerts, 5 T1 (A -19.5k); 13:00-15:00 17 alerts, 5 T1.
Consistency across the two halves: before 11:30 beat live in both halves for both plans; before 12:00 beat live on A in both halves, B flat; skip 11:30-12:59 equal in the first half, much better in 7-11 Dec (mid-day weakness is mostly the gate week).
Day by day (10 days): before 11:30 beat live on A 5 days / B 4; before 12:00 6 / 5; skip 11:30-12:59 4 / 5.
Alerts per day / month (21 days, after est. charges, B / A): live 6.0 -> B 37.6k A 75.4k; before 11:30 2.1 -> B 58.9k A 137.4k; before 12:00 2.7 -> B 40.4k A 102.6k; skip 11:30-12:59 3.8 -> B 59.8k A 121.9k.
Costs: fewer alerts (real-money checklist needs 80 alerts in 4 weeks; at 2-4 a day that takes longer), more weight on the early-morning market, selection bias (cutoffs chosen after seeing the data).
