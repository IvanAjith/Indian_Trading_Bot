# Idea from Ajith (3 Dec 2026) - daily profit lock. For the Friday 4 Dec meeting; implement only after the meeting, with approval.

Proposal: once the day's BOOKED profit reaches Rs 10,000 (Plan A, full plan) or Rs 5,000 (Plan B, 1 lot sold at T1), exit all open trades, send "<amount> profit as of now, exiting as per our daily plan limit", and raise the alert score threshold for the rest of the day so no weaker calls are taken.

First look at the journal (26 Nov - 2 Dec, alerts only; calls opened after the trigger skipped; trades already open assumed to finish as they did - approximation):
- Plan A, limit 10,000: triggers on 30 Nov (13:04, booked +12,122; skips NIFTY +1,305, KOTAKBANK -200, INFY -1,248, SBILIFE -960) and 2 Dec (10:57, +11,886; skips BPCL -434, OBEROIRLTY -1,694). Day results 11,018 -> 12,122 and 9,758 -> 11,886. Week total -380 -> +2,853.
- Plan B, limit 5,000: triggers 30 Nov (12:23) and 2 Dec (10:57). Week total -3,973 -> -2,140.
- Never triggers on 26 Nov, 27 Nov, 1 Dec (the losing or flat days) - so it protects good days; it does nothing for the bad ones.
Design questions for the meeting: (1) booked only, or including open profit; (2) amounts (Rs 10,000 = 10% of the Rs 1 lakh account, scale with capital?); (3) exit open trades or let them run with a trailing stop (open trades at the trigger could still reach T2/T3); (4) 'stop new calls' vs 'raise the score to X' (what X?); (5) a matching daily LOSS limit; (6) the Telegram wording; (7) 2 trigger days in 5 is a small sample.

## Ajith's answers (3 Dec 2026) - draft spec, implement ONLY after the weekly meeting and his approval
1. Count OPEN profit too (booked + open). When total reaches the limit: exit ALL open trades at the current price (accepting less upside than T2/T3 or a trailing stop), and send "<amount> profit as of now, exiting as per our daily plan limit".
2. After the lock: only calls with a score of 85 or 90 or higher; if none qualifies, no trades for the rest of the day (that is fine).
3. Limit: at least Rs 5,000 with Plan B (1 lot, T1), aiming at about Rs 1 lakh a month; scale later (with lots/capital) and raise the amount once it works.
4. Daily loss limit: Ajith has no number; Claude to suggest.

Facts checked (3 Dec):
- Score: of 80 tracked trades (26 Nov - 2 Dec) the highest score was 77.6; 4 reached 75+, none 80+. So 'score 85/90 after the lock' means in practice no more calls that day (same result either way; 85 would still allow an exceptional call if scoring changes later).
- Replay with open profit (premium paths exist for 30 Nov - 2 Dec): triggers at the same moments as the booked-only version (30 Nov 12:23, 2 Dec 10:57) and gives the same results: 30 Nov Plan B 4,793 -> 5,562; 2 Dec 4,879 -> 5,943; 1 Dec never triggers.
- Realism of Rs 1 lakh a month: needs about Rs 5,000 on every one of ~20 days. Plan B reached Rs 5,000 on 0 of 5 days (best day 4,879); 2 of 5 days came within 1k. The lock protects good days; it does not create profit on flat or losing days. At the last 3 days' pace Plan B is about +2,700 a day (~54k a month) but that is 3 days. More lots (e.g. 2 lots) scale both profit and loss; the loss cap is Rs 4,000 per lot.
- Daily loss limit: replaying 'booked' losses with limits of 3,000 / 4,000 / 5,000 changed nothing, because on 27 Nov both stop-outs (ADANIPORTS 10:08, BEL 10:38) were already open before either stopped out. A loss limit must therefore count OPEN loss and exit at market to help. No premium path exists for 27 Nov, so it cannot be replayed exactly. Suggested starting values: Plan B -Rs 4,000 per day (one full 1-lot stop-out, equal to the per-lot cap), Plan A -Rs 8,000 (2 lots); review after more data.
