# Pattern: the alert comes after the move (26 Nov - 1 Dec 2026, rules v2 and v1 journal)

## What the data says
Stock alerts that came on a stock the bot was ALREADY tracking silently earlier the same day: 11 alerts, 3 wins, 1 reached T1, net -Rs 33,140.
Stock alerts with no earlier silent track (first time the bot saw it as a setup): 3 alerts, 1 win, 1 reached T1, net +Rs 4,445 (HAL +7,749, KOTAKBANK -200, VMM -3,104).
Small samples (14 stock alerts in 4 days) - a strong hint, not a conclusion.

| Day | Stock | Silent entry (score) | What the silent trade did | Alert (score) | Alert result |
|---|---|---|---|---|---|
| 26 Nov | APLAPOLLO | 10:00 (66.2) | T1 at 10:02, peak +25.8% | 13:53 (75.2) | square-off -4,522 |
| 26 Nov | DLF | 13:27 (68.7) | no T1 | 13:59 (75.7) | +570 |
| 26 Nov | HDFCBANK | 10:43 (67.4) | no T1 | 14:26 (77.6) | +520 |
| 26 Nov | HINDUNILVR | 13:59 (65.6) | no T1 | 14:03 (75.5) | -2,610 |
| 27 Nov | ADANIPORTS | 09:29 (63.4) | no T1 | 10:08 (72.9) | stopped -11,134 |
| 27 Nov | BEL | 10:37 (68.6) | no T1 | 10:38 (70.0) chased | stopped -7,667 |
| 30 Nov | BEL | 10:38 (60.4) | T1 10:56, all targets, peak +31% | 12:04 (74.8) chased | T1 then cost stop +2,209 |
| 30 Nov | INFY | 11:30 (60.7) | T1 14:18, peak +20% | 14:31 (70.0) chased | square-off -1,248 |
| 30 Nov | SBILIFE | 13:16 (65.3) | no T1 | 14:43 (70.3) | square-off -960 |
| 1 Dec | LICHSGFIN | 10:35 (64.8) | T1 11:37, all targets, +28.7% | 12:35 (70.4) chased | stopped -8,020 |
| 1 Dec | NHPC | 13:38 (68.4) | no T1 | 14:22 (70.0) | square-off -278 |

Also: alerts by entry hour (stocks): 10h 0/2 won, 12h 2/3, 13h 1/3, 14h 1/6. Silent stock T1 rate by entry hour: 9h 0/7, 10h 3/8, 11h 2/4, 12h 2/4, 13h 2/14, 14h 1/8.
Alerts tagged 'chased': 1 win of 5; not chased: 7 wins of 13 (all journal days).

## How it works (mechanism)
- Score = 0.40 momentum + 0.20 volume + 0.30 OI + 0.10 IV. Volume is today's volume so far divided by a whole-day average (VOLUME_TIME_ADJUST False), so before ~13:00 most stocks score ~0 on volume and sit at 60-66 even with a strong trend and aligned OI. The score crosses 70 only when the day's volume (or the continuation bonus) catches up, which is usually after the price has moved - hence 'chased'.
- Stocks that were set up early and moved early (APLAPOLLO, BEL, INFY, LICHSGFIN) were the silent winners; the alert fired when the score finally reached 70, near the top, and the alert entry had no room left.

## What can be done (candidates, none applied; for the lab and the weekly meeting)
1. Time-of-day volume adjustment (VOLUME_TIME_ADJUST, profile already in config): lets the early setups reach 70 near the start of the move.
2. Skip or downgrade alerts on a stock already tracked silently for a long time with premium already well above the earlier silent entry ('chased' gate).
3. Promote a heads-up (65-69.9) to a call when OI is aligned and the 15-minute trend agrees.
4. Do nothing (alerts after the move lose, so the bot's late alerts are the ones to avoid: later heads-up, no call).
