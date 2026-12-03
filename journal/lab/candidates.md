# Rule lab - candidates (cumulative)

## Candidate rules (the live rules do not change until the weekly meeting approves one)

Only out-of-sample days (after the candidate was proposed, clean data, live volume) count as evidence.

### rsi_cap_65 - momentum earns no extra credit for RSI above 65 (calls) / below 35 (puts) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 3 alerts, 2 wins, 2 reached T1, +₹12,862.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 12 alerts, 5 wins, 3 reached T1, -₹8,034.
- Trade-off out-of-sample: drops 3 winner(s), avoids 9 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### stretched_penalty_10 - stretched-trend penalty doubled (stocks): -10 instead of -5 (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 4 alerts, 3 wins, 3 reached T1, +₹20,201.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 20 alerts, 6 wins, 4 reached T1, -₹22,270.
- Trade-off out-of-sample: drops 2 winner(s), avoids 2 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### continuation_bonus_10 - continuation profile bonus raised to +10 (from +6) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 6 alerts, 5 wins, 3 reached T1, +₹21,291.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 24 alerts, 9 wins, 7 reached T1, -₹5,387.
- Trade-off out-of-sample: drops 0 winner(s), avoids 2 loser(s), adds 1 winner(s) and 1 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### oi_must_agree - no alert unless open interest agrees with the trade (stocks) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 6 alerts, 5 wins, 3 reached T1, +₹21,291.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 23 alerts, 7 wins, 5 reached T1, -₹28,040.
- Trade-off out-of-sample: drops 1 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### move_1pct_with_trade - no stock alert unless the stock is already 1%+ in the trade's direction today (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 6 alerts, 5 wins, 3 reached T1, +₹21,291.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 18 alerts, 4 wins, 3 reached T1, -₹42,658.
- Trade-off out-of-sample: drops 4 winner(s), avoids 2 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### volume_credit_only_if_move_agrees - volume only earns its points when today's move agrees with the trade (high volume on a rally is no support for a put) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 5 wins, 3 reached T1, +₹2,491.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 23 alerts, 7 wins, 5 reached T1, -₹28,040.
- Trade-off out-of-sample: drops 1 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### daily_price_vs_ema9 - no stock alert unless the stock's price is on the right side of its DAILY EMA9 (above for a call, below for a put); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 5 wins, 3 reached T1, +₹2,491.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 24 alerts, 8 wins, 6 reached T1, -₹16,154.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### daily_ema_gap_1pct - no stock alert unless the DAILY EMA9/EMA20 gap is at least 1% in the trade's direction (a real trend, not a thin one); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 5 wins, 3 reached T1, +₹2,491.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 19 alerts, 7 wins, 5 reached T1, -₹21,251.
- Trade-off out-of-sample: drops 1 winner(s), avoids 4 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### continuation_late_day - the continuation bonus counts only once the day's direction is established (entry 11:30 or later) and is raised there (+8 more); an early 'continuation' (first 2 hours) loses its +6 (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 6 wins, 4 reached T1, +₹13,707.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 27 alerts, 9 wins, 6 reached T1, -₹10,802.
- Trade-off out-of-sample: drops 0 winner(s), avoids 1 loser(s), adds 1 winner(s) and 3 loser(s).
- Verdict: **too early** (27 out-of-sample alerts; need about 30).

### room_to_level_1pct - no alert unless there is at least 1% of room to the next support (put) / resistance (call) - the next level from the 20-day high/low, previous day high/low, pivots and round numbers; rows without levels pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 5 wins, 3 reached T1, +₹2,491.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 2 alerts, 0 wins, 0 reached T1, -₹1,703.
- Trade-off out-of-sample: drops 8 winner(s), avoids 14 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### alert_score_73 - raise the alert score from 70 to 73 (the 70-72.9 band went 0 for 4 on 26-27 Nov) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 2 alerts, 2 wins, 2 reached T1, +₹15,813.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 5 alerts, 2 wins, 2 reached T1, -₹855.
- Trade-off out-of-sample: drops 6 winner(s), avoids 13 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### nifty_with_trade - no stock alert unless NIFTY's move today agrees with the trade (a call needs NIFTY flat or up, a put needs it flat or down) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 3 alerts, 3 wins, 2 reached T1, +₹15,352.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 12 alerts, 5 wins, 4 reached T1, +₹3,674.
- Trade-off out-of-sample: drops 3 winner(s), avoids 9 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### momentum_part_min_60 - no alert unless the momentum part of the score is at least 60 (a thin daily trend cannot be carried over the line by volume alone); rows without score parts pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 7 alerts, 5 wins, 3 reached T1, +₹13,625.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 21 alerts, 7 wins, 5 reached T1, -₹14,996.
- Trade-off out-of-sample: drops 1 winner(s), avoids 2 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### min_premium_10 - no alert when the option premium is under Rs 10 (tiny premiums have big relative spreads and a stop worth only a few ticks) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 7 alerts, 5 wins, 3 reached T1, +₹5,595.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 20 alerts, 6 wins, 5 reached T1, -₹22,878.
- Trade-off out-of-sample: drops 2 winner(s), avoids 2 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### intraday_15m_must_agree - no alert unless the stock's 15-minute EMA9 vs EMA20 agrees with the trade (rows without intraday data pass) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 8 alerts, 5 wins, 3 reached T1, +₹2,491; with the rule 8 alerts, 5 wins, 3 reached T1, +₹2,491.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 21 alerts, 6 wins, 5 reached T1, -₹20,963.
- Trade-off out-of-sample: drops 3 winner(s), avoids 1 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### window_0950_1430 - alerts only between 09:50 and 14:30 (skip the opening half hour and the last stretch) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 3 reached T1, +₹21,291; with the rule 6 alerts, 5 wins, 3 reached T1, +₹21,291.
- **Out-of-sample:** live 24 alerts, 8 wins, 6 reached T1, -₹16,154; with the rule 21 alerts, 7 wins, 5 reached T1, -₹13,391.
- Trade-off out-of-sample: drops 2 winner(s), avoids 2 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).
