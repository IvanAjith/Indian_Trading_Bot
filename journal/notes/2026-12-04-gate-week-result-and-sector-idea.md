# 4 Dec - what the week looks like with the NIFTY gate, and Ajith's sector idea

## Week with the strict NIFTY gate (actual alerts minus the blocked ones; in-sample, 26 Nov-4 Dec)
| | Without gate | With gate |
|---|---|---|
| Alerts | 50 | 24 |
| Wins | 20 (40%) | 13 (54%) |
| Reached T1 | 14 (28%) | 10 (42%) |
| Plan A P&L | -27,895 (-1.55%) | +34,679 (+4.06%) |
| Plan B P&L | -24,591 (-2.80%) | +9,731 (+2.39%) |
| Money invested, all trades A / B | 1,796,489 / 878,331 | 854,498 / 407,336 |
| Highest capital in use at once, A / B | 281,778 / 140,889 | 143,561 / 71,780 |
| Average daily peak capital A / B | 158,433 / 78,649 | 77,242 / 38,053 |
Per day with gate (A): 26 Nov +3,338 | 27 Nov no alerts | 30 Nov +11,018 | 1 Dec no alerts | 2 Dec +11,452 | 3 Dec -8,700 | 4 Dec +17,571.
Lab replay (also lets later qualifying signals in): 22 alerts, 12 wins, 10 T1, A +36,597, B +13,217.
Caveats: in-sample; blocked alerts are removed, not replaced; 2 of 7 days had no alerts at all.

## Sector idea (Ajith): use the stock's sector direction (e.g. banking for AXISBANK) in addition to NIFTY
Today the bot looks only at NIFTY and the stock's own move; no sector input. Partial backtest possible only for banks/financials (BANKNIFTY/FINNIFTY readings in the regime log, 30 Nov-4 Dec): 29 trades. Agree with sector index: 18 trades, -14,373; against: 11 trades, +6,010; agree with NIFTY 16 trades +284 vs against NIFTY 13 trades -8,647. No usable signal, too small, and sector and NIFTY mostly moved together. INCONCLUSIVE.
Proposal: data only from next week - tag every signal with its sector and the sector's day move (peer average of the F&O stocks of that sector the bot already scans, no extra API calls), test after 2 weeks; do not add a second gate this week (one rule change per week).
