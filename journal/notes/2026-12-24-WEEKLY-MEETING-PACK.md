# Weekly meeting - Thu 24 Dec 2026 (Fri 25 Dec is an NSE holiday). Next trading day: Mon 28 Dec.
Centre: higher-quality calls, higher profit %, especially Plan B. All figures paper, 21 sessions 26 Nov - 24 Dec, journal outcomes.

## Cumulative by decision (apply each rule to the whole list of dates; before charges, alerted trades)
| Step | Alerts | T1 | Plan A | Plan B | B net of charges | Weekly B net (W 26-27 Nov, 30 Nov-4 Dec, 7-11, 14-18, 21-24 Dec; thousand) | Worst day B |
|---|---|---|---|---|---|---|---|
| 0 no gates, score 70 only | 183 | 39% | -102,367 (-1.9%) | -52,118 (-2.0%) | -65,646 | -1.9, -17.5, +11.6, -48.7, -9.2 | -23,068 |
| 1 + day-move gate 0.5% + NIFTY strict (7 Dec) | 143 | 40% | -76,348 (-1.9%) | -34,747 (-1.7%) | -45,159 | +2.0, +6.5, +11.3, -46.0, -19.1 | -20,197 |
| 2 + dead zone 0.2% (16 Dec, LIVE now) | 99 | 47% | -3,040 (-0.1%) | +6,008 (+0.5%) | -1,098 | +1.8, +6.0, +26.4, -17.7, -17.6 | -11,346 |
| 3 + package (proposed) | 43 | 74% | +80,463 (+6.7%) | +46,310 (+7.8%) | +43,114 | +1.8, +8.6, +19.6, +4.4, +8.7 | -2,959 |
Every step improved the cumulative result. Step 3 was chosen on the data up to 22 Dec (in-sample); the two days after it (23-24 Dec, 5 package trades) are out-of-sample: package B net +3,389 vs live -9,596 (package T1 4 of 5). Path-replay (1-minute data, charges, Rs 50,000 account with real timing): live B net -9,066 (-0.7%), account -5%, worst day -12,464, max drawdown -39,676; package B net +40,925 (+7.3%), account +82%, worst day -2,821, max drawdown -2,821.

## Stop/target on the package alerts (40 alerts with paths)
live stop 20% / T1 +15%: T1 68%, one stop wipes 1.01 T1 wins, B +44,125, A +77,274. T1 +20%: T1 52%, wipes 0.78, B +39,440, A +83,298. Stop 25%/T1 +20%: B +39,817, A +86,935 (since 16 Dec better than live in both). Keep stop 20% and T1 +15% for now; T1 +20% stays a shadow row.

## Promotion criteria set on 22 Dec (all three met)
Cumulative B net after charges over 23-24 Dec: package +3,389 vs live -9,596 (met). Never worse than live by more than 3,000 on a day (met: +260 and +12,725 better). T1 rate at least 50% (met: 4 of 5). Caveat: 5 trades, one bearish day.

## Decisions asked
1. Promote package_final_22dec live from Mon 28 Dec (early 65 before 11:00 for stocks, stock volume 0.8-10x, no alerts from 13:30, premium >= Rs 5, stock puts need NIFTY <= -0.5%). Options: full package / the four-part version without the early-65 rule / wait one more week.
2. Keep stop 20% and T1 +15% (T1 +20% shadow).
3. Add +/-25% day-change guard (BOSCHLTD 23 Dec showed -94% = a corporate-action price adjustment).
4. After promotion run a 10-session check: Plan B net after charges above the live-rules replay for the same days, return on invested >= 3%, T1 >= 50%; stop and revisit if Plan B is below replay by more than Rs 3,000 or two losing weeks.
Carry-forward: flat-day range for the dead zone; protect/loss notes; index triggers (shadow only: 23 Dec 2 of 10 T1, 24 Dec 6 of 10); stale-volume (volume_raw logging running); alert-after-the-move (early-65 addresses it); real-money checklist 1 of 4; security-log check of the 23 Dec cancel (user action).
