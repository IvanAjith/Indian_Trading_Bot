# Rule lab - candidates (cumulative)

## Candidate rules (the live rules do not change until the weekly meeting approves one)

Only out-of-sample days (after the candidate was proposed, clean data, live volume) count as evidence.

### no_alert_after_13 - no alert at 13:00 or later (silent tracking continues): alerts after 13:00 so far reached T1 3 of 25 times (proposed 2026-12-09)
- In-sample (shaped by these days, do not trust): live 50 alerts, 28 wins, 22 reached T1, +₹48,046; with the rule 35 alerts, 23 wins, 19 reached T1, +₹51,485.
- **Out-of-sample:** live 5 alerts, 2 wins, 0 reached T1, -₹7,607; with the rule 4 alerts, 2 wins, 0 reached T1, -₹5,920.
- Trade-off out-of-sample: drops 0 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (5 out-of-sample alerts; need about 30).

### no_alert_after_14 - no alert at 14:00 or later (silent tracking continues) (proposed 2026-12-09)
- In-sample (shaped by these days, do not trust): live 50 alerts, 28 wins, 22 reached T1, +₹48,046; with the rule 42 alerts, 23 wins, 19 reached T1, +₹33,293.
- **Out-of-sample:** live 5 alerts, 2 wins, 0 reached T1, -₹7,607; with the rule 4 alerts, 2 wins, 0 reached T1, -₹5,920.
- Trade-off out-of-sample: drops 0 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (5 out-of-sample alerts; need about 30).

### morning_only_before_12 - no alert at 12:00 or later (silent tracking continues); the afternoon entries reached Target 1 only 12-29% of the time vs 53% for 10:00-11:00 (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 22 alerts, 12 wins, 10 reached T1, +₹36,597; with the rule 8 alerts, 6 wins, 6 reached T1, +₹30,296.
- **Out-of-sample:** live 33 alerts, 18 wins, 12 reached T1, +₹3,842; with the rule 16 alerts, 11 wins, 9 reached T1, +₹13,893.
- Trade-off out-of-sample: drops 7 winner(s), avoids 10 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹10,051 out-of-sample; check the trade-off line before approving. One change per week.

### morning_window_10_11 - alerts only for entries 10:00-10:59 (the strongest hour so far; very few alerts, so a hint only) (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 22 alerts, 12 wins, 10 reached T1, +₹36,597; with the rule 5 alerts, 4 wins, 4 reached T1, +₹28,719.
- **Out-of-sample:** live 33 alerts, 18 wins, 12 reached T1, +₹3,842; with the rule 8 alerts, 7 wins, 7 reached T1, +₹20,689.
- Trade-off out-of-sample: drops 11 winner(s), avoids 14 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹16,847 out-of-sample; check the trade-off line before approving. One change per week.

### time_tilt_5 - score +5 for entries 10:00-11:59 (more morning calls) and -5 from 12:00 (fewer afternoon calls); shadow-logged live (parts.time_tilt), replayed here (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 22 alerts, 12 wins, 10 reached T1, +₹36,597; with the rule 11 alerts, 8 wins, 8 reached T1, +₹33,607.
- **Out-of-sample:** live 33 alerts, 18 wins, 12 reached T1, +₹3,842; with the rule 21 alerts, 13 wins, 11 reached T1, +₹10,632.
- Trade-off out-of-sample: drops 6 winner(s), avoids 9 loser(s), adds 1 winner(s) and 2 loser(s).
- Verdict: better by +₹6,790 out-of-sample; check the trade-off line before approving. One change per week.

### rsi_cap_65 - momentum earns no extra credit for RSI above 65 (calls) / below 35 (puts) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,492.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 29 alerts, 15 wins, 11 reached T1, +₹2,994.
- Trade-off out-of-sample: drops 12 winner(s), avoids 11 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹22,093 out-of-sample; check the trade-off line before approving. One change per week.

### stretched_penalty_10 - stretched-trend penalty doubled (stocks): -10 instead of -5 (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 2 alerts, 2 wins, 2 reached T1, +₹14,832.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 45 alerts, 23 wins, 17 reached T1, +₹13,595.
- Trade-off out-of-sample: drops 4 winner(s), avoids 3 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹11,492 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_bonus_10 - continuation profile bonus raised to +10 (from +6) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 57 alerts, 28 wins, 22 reached T1, +₹1,541.
- Trade-off out-of-sample: drops 1 winner(s), avoids 2 loser(s), adds 2 winner(s) and 6 loser(s).
- Verdict: worse by -₹23,546 out-of-sample; check the trade-off line before approving. One change per week.

### oi_must_agree - no alert unless open interest agrees with the trade (stocks) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 50 alerts, 25 wins, 18 reached T1, +₹7,377.
- Trade-off out-of-sample: drops 2 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹17,710 out-of-sample; check the trade-off line before approving. One change per week.

### move_1pct_with_trade - no stock alert unless the stock is already 1%+ in the trade's direction today (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 47 alerts, 25 wins, 19 reached T1, +₹17,906.
- Trade-off out-of-sample: drops 2 winner(s), avoids 3 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹7,181 out-of-sample; check the trade-off line before approving. One change per week.

### volume_credit_only_if_move_agrees - volume only earns its points when today's move agrees with the trade (high volume on a rally is no support for a put) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 51 alerts, 26 wins, 19 reached T1, +₹13,201.
- Trade-off out-of-sample: drops 1 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹11,886 out-of-sample; check the trade-off line before approving. One change per week.

### daily_price_vs_ema9 - no stock alert unless the stock's price is on the right side of its DAILY EMA9 (above for a call, below for a put); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 52 alerts, 27 wins, 20 reached T1, +₹25,087.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### daily_ema_gap_1pct - no stock alert unless the DAILY EMA9/EMA20 gap is at least 1% in the trade's direction (a real trend, not a thin one); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 46 alerts, 25 wins, 19 reached T1, +₹24,592.
- Trade-off out-of-sample: drops 2 winner(s), avoids 4 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹495 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_late_day - the continuation bonus counts only once the day's direction is established (entry 11:30 or later) and is raised there (+8 more); an early 'continuation' (first 2 hours) loses its +6 (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 4 alerts, 4 wins, 3 reached T1, +₹18,902.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 53 alerts, 24 wins, 17 reached T1, +₹4,514.
- Trade-off out-of-sample: drops 5 winner(s), avoids 2 loser(s), adds 2 winner(s) and 6 loser(s).
- Verdict: worse by -₹20,573 out-of-sample; check the trade-off line before approving. One change per week.

### room_to_level_1pct - no alert unless there is at least 1% of room to the next support (put) / resistance (call) - the next level from the 20-day high/low, previous day high/low, pivots and round numbers; rows without levels pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 1 alerts, 0 wins, 0 reached T1, -₹1,425.
- Trade-off out-of-sample: drops 27 winner(s), avoids 24 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹26,512 out-of-sample; check the trade-off line before approving. One change per week.

### alert_score_73 - raise the alert score from 70 to 73 (the 70-72.9 band went 0 for 4 on 26-27 Nov) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 17 alerts, 11 wins, 9 reached T1, +₹20,310.
- Trade-off out-of-sample: drops 16 winner(s), avoids 19 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹4,777 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_with_trade - no stock alert unless NIFTY's move today agrees with the trade (a call needs NIFTY flat or up, a put needs it flat or down) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 52 alerts, 27 wins, 20 reached T1, +₹25,087.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### lift_nifty_gate - UNDO the live NIFTY-direction gate (4 Dec): shows what the gate blocks - positive 'better' here means the gate is costing money (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 22 alerts, 12 wins, 10 reached T1, +₹36,597; with the rule 48 alerts, 20 wins, 15 reached T1, -₹14,894.
- **Out-of-sample:** live 33 alerts, 18 wins, 12 reached T1, +₹3,842; with the rule 37 alerts, 20 wins, 14 reached T1, +₹10,571.
- Trade-off out-of-sample: drops 0 winner(s), avoids 1 loser(s), adds 2 winner(s) and 3 loser(s).
- Verdict: better by +₹6,729 out-of-sample; check the trade-off line before approving. One change per week.

### momentum_part_min_60 - no alert unless the momentum part of the score is at least 60 (a thin daily trend cannot be carried over the line by volume alone); rows without score parts pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 48 alerts, 25 wins, 19 reached T1, +₹22,910.
- Trade-off out-of-sample: drops 2 winner(s), avoids 2 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹2,178 out-of-sample; check the trade-off line before approving. One change per week.

### min_premium_10 - no alert when the option premium is under Rs 10 (tiny premiums have big relative spreads and a stop worth only a few ticks) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 39 alerts, 19 wins, 14 reached T1, +₹4,140.
- Trade-off out-of-sample: drops 8 winner(s), avoids 5 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹20,946 out-of-sample; check the trade-off line before approving. One change per week.

### intraday_15m_must_agree - no alert unless the stock's 15-minute EMA9 vs EMA20 agrees with the trade (rows without intraday data pass) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 51 alerts, 26 wins, 19 reached T1, +₹20,872.
- Trade-off out-of-sample: drops 2 winner(s), avoids 0 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: worse by -₹4,215 out-of-sample; check the trade-off line before approving. One change per week.

### window_0950_1430 - alerts only between 09:50 and 14:30 (skip the opening half hour and the last stretch) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 3 alerts, 3 wins, 2 reached T1, +₹15,352; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 52 alerts, 27 wins, 20 reached T1, +₹25,087; with the rule 46 alerts, 24 wins, 18 reached T1, +₹30,444.
- Trade-off out-of-sample: drops 4 winner(s), avoids 3 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: better by +₹5,357 out-of-sample; check the trade-off line before approving. One change per week.
