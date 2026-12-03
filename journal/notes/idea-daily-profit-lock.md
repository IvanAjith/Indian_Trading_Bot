# Idea from Ajith (3 Dec 2026) - daily profit lock. For the Friday 4 Dec meeting; implement only after the meeting, with approval.

Proposal: once the day's BOOKED profit reaches Rs 10,000 (Plan A, full plan) or Rs 5,000 (Plan B, 1 lot sold at T1), exit all open trades, send "<amount> profit as of now, exiting as per our daily plan limit", and raise the alert score threshold for the rest of the day so no weaker calls are taken.

First look at the journal (26 Nov - 2 Dec, alerts only; calls opened after the trigger skipped; trades already open assumed to finish as they did - approximation):
- Plan A, limit 10,000: triggers on 30 Nov (13:04, booked +12,122; skips NIFTY +1,305, KOTAKBANK -200, INFY -1,248, SBILIFE -960) and 2 Dec (10:57, +11,886; skips BPCL -434, OBEROIRLTY -1,694). Day results 11,018 -> 12,122 and 9,758 -> 11,886. Week total -380 -> +2,853.
- Plan B, limit 5,000: triggers 30 Nov (12:23) and 2 Dec (10:57). Week total -3,973 -> -2,140.
- Never triggers on 26 Nov, 27 Nov, 1 Dec (the losing or flat days) - so it protects good days; it does nothing for the bad ones.
Design questions for the meeting: (1) booked only, or including open profit; (2) amounts (Rs 10,000 = 10% of the Rs 1 lakh account, scale with capital?); (3) exit open trades or let them run with a trailing stop (open trades at the trigger could still reach T2/T3); (4) 'stop new calls' vs 'raise the score to X' (what X?); (5) a matching daily LOSS limit; (6) the Telegram wording; (7) 2 trigger days in 5 is a small sample.
