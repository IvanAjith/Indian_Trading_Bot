# Daily report - Wednesday 9 Dec 2026

## 1. Result per alert (12 alerts)
Day: Plan A -Rs 13,587, Plan B -Rs 5,367 (before charges). 3 of 12 reached T1.
| Window | Alerts | Reached T1 | Plan A |
|---|---|---|---|
| before 11:00 | 4 (KPITTECH, ETERNAL, TATAELXSI, DMART) | 3 | +5,584 |
| 11:00-13:00 | 4 (INDHOTEL, PIIND, 360ONE, TCS) | 0 | -15,152 |
| 13:00 onward | 4 (ANANDRATHI, ADANIGREEN, ADANIPOWER, HCLTECH) | 0 | -4,019 |
Winners: KPITTECH (T1+T2, +7,138), ETERNAL, TATAELXSI. The three small "wins" 360ONE, HCLTECH were square-off scraps, not T1.

## 2-3. Silent trades / losers
22 silent trades: 10 profit, 12 loss, -Rs 33,467 would-have. Losers were spread across the day; stops hit INDHOTEL, DMART, PIIND (-20%).

## 4. Alert timing
Every alert after 11:00 failed to reach T1 (0 of 8). Same pattern as 7-8 Dec: the early window works, later calls do not.

## 5. Late-call cutoff (replay, in-sample)
No alerts from 13:00 would have saved Rs 4,019 on Plan A today (4 losers removed, no winner lost). Gate-adjusted history to date: 13:00 cutoff keeps about the same profit with 11 fewer alerts; 14:00 cutoff gives up profit. Needs out-of-sample data before any rule.

## 6. Bot health / checks
259 scans, 200 symbols/scan. 256 of 256 rows clean. Release stamp present.
Not yet in the 9 Dec run (code started before PRs #58/#59): `dte`, `dip_marks`, caution message, cutoff lab candidates. They start on 10 Dec.
Limit notes: Plan A peaked about +11,510 (12:27) and Plan B about +7,182 (12:12), both above the +5,000 lock, and both ended below the loss limits late in the day. Times are approximate - please confirm which notes arrived and when.
Possible flaw (not yet fixed): the limit flag is per plan per day, so a plan that sent its profit note cannot send a later loss note. Offer: allow one profit and one loss note per plan.

## 7. Recommendations
- Bug-fix (on approval): allow both a profit and a loss limit note per plan per day; make the lab's blocked-trade replay respect the over-budget filter (lift_nifty_gate +14,592 is overstated because NAUKRI could not be alerted).
- Rule ideas (meeting only, lab-tested first): flat zone for the NIFTY gate; late-call cutoff 13:00; early-window idea (overlaps the "do not lower the threshold" item).
- Early caution (not live today): my replay of an -8% caution on 9 Dec's alerts would have cut Plan B by about Rs 11,168 (assumes exit 1% below the caution price): KPITTECH, ETERNAL and TATAELXSI dipped 8% and then reached T1. One day, in-sample; the real monitor starts 10 Dec. Keep/tighten/drop is for the meeting.
- Gate effect today: ZYDUSLIFE blocked, saving about Rs 2,655.
- Plan B on Rs 50,000: 7 of 12 alerts fit, +2,365; Rs 1 lakh: 11 of 12, -5,571 (fewer trades helped today, luck).

## 8. Running agenda for 11 Dec
Flat zone for the NIFTY gate; early-window rule vs trending-day dependence; late-call cutoff 13:00/13:30/14:00; time tilt (contradicted 8 Dec, mixed 9 Dec); expiry-day handling; caution keep/tighten/drop; sector (no consistent effect); limit-note fix; Plan B capital timing; NIFTY-agree score boost candidate (offered, awaiting answer).

## 9. Patterns learned (see PATTERN-LEDGER.md)
- Early alerts (before 11:00) 3/4 T1; later alerts 0/8 - third day in a row the early window beats the rest (REPLICATED).
- IT calls (KPITTECH, TATAELXSI) won early; TCS and HCLTECH, entered 12:59 and 14:39, did not - time beat sector (sector still NO EDGE).
- Puts: PIIND, ADANIGREEN, ADANIPOWER all failed on a mildly up NIFTY day.
- Score band 75+ alerts: KPITTECH won; ADANIPOWER (76) and HCLTECH (75) lost - still no score edge.
