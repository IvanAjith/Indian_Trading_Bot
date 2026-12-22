# Stop-to-target ratio on top of the package (22 Dec 2026) - replay on 1-minute premium paths, stock alerts only
Method: each alert replayed on its recorded premium path (+ after-exit path): Plan B = 1 lot sold at T1; Plan A = 1 lot at T1 + 1 lot at 2 x T1 with the stop moved to cost after T1; full stop fills at the observed price, cost stop at cost; 1% slippage. This is more optimistic than the journal's recorded outcomes (no 20-second monitor gaps), so compare rows with each other, not with the journal totals.
Package alerts (47 with paths; package = early 65 + volume 0.8-10x + no alerts from 13:00) / return on invested:
| Stop / T1 | T1 hit | stop | square-off | one stop wipes (T1 wins) | Plan B | Plan A | B since 16 Dec |
| 20 / +15 (live) | 62% | 15% | 23% | 1.28 | +39,419 (6.1%) | +79,561 (6.1%) | +17,273 |
| 20 / +20 | 49% | 15% | 36% | 0.93 | +44,104 (6.8%) | +98,823 (7.6%) | +23,874 |
| 20 / +25 | 36% | 15% | 49% | 0.74 | +40,852 (6.3%) | +80,683 (6.2%) | +25,934 |
| 25 / +20 | 49% | 15% | 36% | 1.09 | +40,666 (6.3%) | +91,947 (7.1%) | +21,922 |
| 15 / +20 | 45% | 28% | 28% | 0.82 | +28,742 (4.4%) | +71,770 (5.5%) | +13,404 |
| 15 / +15 | 57% | 28% | 15% | 1.13 | +25,825 (4.0%) | +52,030 (4.0%) | +7,971 |
| 20 / +12 | 68% | 15% | 17% | 1.48 | +34,653 (5.3%) | +68,351 (5.3%) | +14,934 |
| 20 / +10 | 68% | 15% | 17% | 1.70 | +26,792 (4.1%) | +65,616 (5.1%) | +11,526 |
| 10 / +10 | 55% | 40% | 4% | 1.13 | +7,805 (1.2%) | +23,928 (1.8%) | +804 |
Same grid on the LIVE alerts (87 with paths): 20/+15 B +12,189 (1.0%), 20/+20 B +15,595 (1.3%), 15/+20 B -5,074. Actual alerts since go-live: one stop wipes 1.46 T1 wins (18 Dec note).
Findings: (1) tightening the stop is the wrong direction (15% stops fire 28% of the time and cost 11-15k); (2) the stop at 20% is right; (3) raising T1 from +15% to +20% on the package alerts lifts Plan B from 6.1% to 6.8% and Plan A 6.1% to 7.6%, and cuts the wipe ratio from 1.28 to 0.93, so one stop is cancelled by one T1 win; hit rate falls 62% -> 49%; square-offs rise 23% -> 36% (they exit at the 14:45/15:10 time stop at a small loss: review the time exit); (4) T1 +25% is slightly worse for B all-days but the best B in the last 3 weeks; (5) T2 = 2 x T1 was assumed (+40%); live is T2 +30%, T3 +50%.
Caveats: in-sample; 47 alerts; the grid is a replay of paths, not live fills; the real-money checklist wants a T1 rate >= 35% (+20% passes at 49%).
Decision for 24 Dec: package + T1 +20% (stop stays 20%). This changes the alert message target prices and the paper exits, so it needs the user's OK; shadow grid now runs nightly on the package alerts.
