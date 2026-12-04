# Rule lab - candidates (cumulative)

## Candidate rules (the live rules do not change until the weekly meeting approves one)

Only out-of-sample days (after the candidate was proposed, clean data, live volume) count as evidence.

### rsi_cap_65 - momentum earns no extra credit for RSI above 65 (calls) / below 35 (puts) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 3 alerts, 2 wins, 2 reached T1, +₹12,862.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 24 alerts, 9 wins, 7 reached T1, -₹23,703.
- Trade-off out-of-sample: drops 6 winner(s), avoids 10 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹6,318 out-of-sample; check the trade-off line before approving. One change per week.

### stretched_penalty_10 - stretched-trend penalty doubled (stocks): -10 instead of -5 (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 4 alerts, 3 wins, 3 reached T1, +₹20,201.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 35 alerts, 13 wins, 10 reached T1, -₹20,676.
- Trade-off out-of-sample: drops 2 winner(s), avoids 3 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹3,291 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_bonus_10 - continuation profile bonus raised to +10 (from +6) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 6 alerts, 5 wins, 3 reached T1, +₹21,291.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 41 alerts, 16 wins, 13 reached T1, -₹15,376.
- Trade-off out-of-sample: drops 0 winner(s), avoids 5 loser(s), adds 1 winner(s) and 5 loser(s).
- Verdict: better by +₹2,009 out-of-sample; check the trade-off line before approving. One change per week.

### oi_must_agree - no alert unless open interest agrees with the trade (stocks) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 6 alerts, 5 wins, 3 reached T1, +₹21,291.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 39 alerts, 14 wins, 11 reached T1, -₹29,270.
- Trade-off out-of-sample: drops 1 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹11,886 out-of-sample; check the trade-off line before approving. One change per week.

### move_1pct_with_trade - no stock alert unless the stock is already 1%+ in the trade's direction today (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 6 alerts, 5 wins, 3 reached T1, +₹21,291.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 34 alerts, 11 wins, 9 reached T1, -₹43,889.
- Trade-off out-of-sample: drops 4 winner(s), avoids 2 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹26,504 out-of-sample; check the trade-off line before approving. One change per week.

### volume_credit_only_if_move_agrees - volume only earns its points when today's move agrees with the trade (high volume on a rally is no support for a put) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 5 wins, 3 reached T1, +₹2,491.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 39 alerts, 14 wins, 11 reached T1, -₹29,270.
- Trade-off out-of-sample: drops 1 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹11,886 out-of-sample; check the trade-off line before approving. One change per week.

### daily_price_vs_ema9 - no stock alert unless the stock's price is on the right side of its DAILY EMA9 (above for a call, below for a put); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 5 wins, 3 reached T1, +₹2,491.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 40 alerts, 15 wins, 12 reached T1, -₹17,384.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### daily_ema_gap_1pct - no stock alert unless the DAILY EMA9/EMA20 gap is at least 1% in the trade's direction (a real trend, not a thin one); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 5 wins, 3 reached T1, +₹2,491.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 30 alerts, 12 wins, 9 reached T1, -₹19,410.
- Trade-off out-of-sample: drops 3 winner(s), avoids 7 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹2,026 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_late_day - the continuation bonus counts only once the day's direction is established (entry 11:30 or later) and is raised there (+8 more); an early 'continuation' (first 2 hours) loses its +6 (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 6 wins, 4 reached T1, +₹13,707.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 43 alerts, 15 wins, 11 reached T1, -₹28,950.
- Trade-off out-of-sample: drops 2 winner(s), avoids 5 loser(s), adds 2 winner(s) and 8 loser(s).
- Verdict: worse by -₹11,566 out-of-sample; check the trade-off line before approving. One change per week.

### room_to_level_1pct - no alert unless there is at least 1% of room to the next support (put) / resistance (call) - the next level from the 20-day high/low, previous day high/low, pivots and round numbers; rows without levels pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 5 wins, 3 reached T1, +₹2,491.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 4 alerts, 1 wins, 1 reached T1, -₹6,430.
- Trade-off out-of-sample: drops 14 winner(s), avoids 22 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹10,955 out-of-sample; check the trade-off line before approving. One change per week.

### alert_score_73 - raise the alert score from 70 to 73 (the 70-72.9 band went 0 for 4 on 26-27 Nov) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 2 alerts, 2 wins, 2 reached T1, +₹15,813.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 10 alerts, 6 wins, 6 reached T1, +₹17,619.
- Trade-off out-of-sample: drops 9 winner(s), avoids 21 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹35,004 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_with_trade - no stock alert unless NIFTY's move today agrees with the trade (a call needs NIFTY flat or up, a put needs it flat or down) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 19 alerts, 9 wins, 8 reached T1, +₹21,245.
- Trade-off out-of-sample: drops 6 winner(s), avoids 15 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹38,629 out-of-sample; check the trade-off line before approving. One change per week.

### momentum_part_min_60 - no alert unless the momentum part of the score is at least 60 (a thin daily trend cannot be carried over the line by volume alone); rows without score parts pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 7 alerts, 5 wins, 3 reached T1, +₹13,625.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 34 alerts, 13 wins, 10 reached T1, -₹16,640.
- Trade-off out-of-sample: drops 2 winner(s), avoids 4 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹745 out-of-sample; check the trade-off line before approving. One change per week.

### min_premium_10 - no alert when the option premium is under Rs 10 (tiny premiums have big relative spreads and a stop worth only a few ticks) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 7 alerts, 5 wins, 3 reached T1, +₹5,595.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 28 alerts, 8 wins, 6 reached T1, -₹36,850.
- Trade-off out-of-sample: drops 7 winner(s), avoids 5 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹19,465 out-of-sample; check the trade-off line before approving. One change per week.

### intraday_15m_must_agree - no alert unless the stock's 15-minute EMA9 vs EMA20 agrees with the trade (rows without intraday data pass) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 5 wins, 3 reached T1, +₹2,491.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 37 alerts, 13 wins, 11 reached T1, -₹22,194.
- Trade-off out-of-sample: drops 3 winner(s), avoids 1 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: worse by -₹4,809 out-of-sample; check the trade-off line before approving. One change per week.

### window_0950_1430 - alerts only between 09:50 and 14:30 (skip the opening half hour and the last stretch) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 6 alerts, 5 wins, 3 reached T1, +₹21,291.
- **Out-of-sample:** live 40 alerts, 15 wins, 12 reached T1, -₹17,384; with the rule 36 alerts, 13 wins, 10 reached T1, -₹18,669.
- Trade-off out-of-sample: drops 3 winner(s), avoids 2 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: worse by -₹1,285 out-of-sample; check the trade-off line before approving. One change per week.
