# Late calls and time to Target 1 - raised by Ajith 2026-12-09, for the 11 Dec meeting (no change now)

Question: some calls take 1-2 hours to reach Target 1, so calls that arrive after 13:00 or 14:00 may not reach it before the 15:10 square-off. What to do?

Data (all trades 26 Nov - 8 Dec, 222 rows; T1 = reached Target 1):
- Time to T1 for the 73 winners: median 31 min, quarter reached it in 15 min, three-quarters within 81 min; 22 of 73 (30%) took more than 60 min, 9 took more than 120 min, longest 252 min. Same median morning (32) and afternoon (29).
- T1 rate by entry time (all trades | alerted only): 09:15-11:00 52% | 71% (12/17, A +30k); 11:00-12:00 28% | 40%; 12:00-13:00 26% | 33%; 13:00-14:00 13% | 0/13 alerted (A -33k); 14:00-15:00 17% | 25% (A +11.7k).
- Alerts after 13:00: 25 alerts, 3 reached T1 (12%), Plan A -21,786, Plan B -11,740 (all before the NIFTY gate and most before 7 Dec); winners were CIPLA, PETRONET, PERSISTENT.
- By minutes left to the 15:10 square-off (all trades): 180+ min left 45%; 120-180 24%; 60-120 14%; under 60 16%.

Reading: time left matters, but it is not the only reason - most winners are fast (median 31 min), so late entries fail mostly because afternoon momentum is weak, with less time as a second reason. 14:00-15:00 alerts were slightly positive in money (few trades, big winners), so a hard cutoff would also cut some winners.

Options for Friday (rule changes; lab-test first): (1) stop alerts at 13:00 (config NO_ALERTS_AFTER, now 14:45); (2) stop at 13:30 or 14:00; (3) after 13:00 require a higher score or only strong stocks; (4) keep alerts but extend nothing (hold to square-off) and show a "time left" line in the message; (5) leave as is and watch the shadow time-tilt. Trade-off: fewer alerts and less learning data versus fewer afternoon losers.
Replay candidate to add to the lab before Friday (replay only): no_alert_after_13 and no_alert_after_14.
