# Rule lab - candidates (cumulative)

## Candidate rules (the live rules do not change until the weekly meeting approves one)

Only out-of-sample days (after the candidate was proposed, clean data, live volume) count as evidence.

### no_alert_after_13 - no alert at 13:00 or later (silent tracking continues): alerts after 13:00 so far reached T1 3 of 25 times (proposed 2026-12-09)
- In-sample (shaped by these days, do not trust): live 49 alerts, 27 wins, 21 reached T1, +₹40,554; with the rule 35 alerts, 23 wins, 19 reached T1, +₹51,485.
- **Out-of-sample:** live 23 alerts, 10 wins, 8 reached T1, -₹22,738; with the rule 18 alerts, 7 wins, 5 reached T1, -₹27,562.
- Trade-off out-of-sample: drops 3 winner(s), avoids 2 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (23 out-of-sample alerts; need about 30).

### no_alert_after_14 - no alert at 14:00 or later (silent tracking continues) (proposed 2026-12-09)
- In-sample (shaped by these days, do not trust): live 49 alerts, 27 wins, 21 reached T1, +₹40,554; with the rule 42 alerts, 23 wins, 19 reached T1, +₹33,293.
- **Out-of-sample:** live 23 alerts, 10 wins, 8 reached T1, -₹22,738; with the rule 21 alerts, 9 wins, 7 reached T1, -₹24,090.
- Trade-off out-of-sample: drops 1 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (23 out-of-sample alerts; need about 30).

### morning_only_before_12 - no alert at 12:00 or later (silent tracking continues); the afternoon entries reached Target 1 only 12-29% of the time vs 53% for 10:00-11:00 (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 21 alerts, 11 wins, 9 reached T1, +₹29,105; with the rule 8 alerts, 6 wins, 6 reached T1, +₹30,296.
- **Out-of-sample:** live 51 alerts, 26 wins, 20 reached T1, -₹11,289; with the rule 27 alerts, 16 wins, 14 reached T1, +₹10,089.
- Trade-off out-of-sample: drops 10 winner(s), avoids 14 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹21,378 out-of-sample; check the trade-off line before approving. One change per week.

### morning_window_10_11 - alerts only for entries 10:00-10:59 (the strongest hour so far; very few alerts, so a hint only) (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 21 alerts, 11 wins, 9 reached T1, +₹29,105; with the rule 5 alerts, 4 wins, 4 reached T1, +₹28,719.
- **Out-of-sample:** live 51 alerts, 26 wins, 20 reached T1, -₹11,289; with the rule 16 alerts, 10 wins, 10 reached T1, +₹15,082.
- Trade-off out-of-sample: drops 16 winner(s), avoids 19 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹26,371 out-of-sample; check the trade-off line before approving. One change per week.

### time_tilt_5 - score +5 for entries 10:00-11:59 (more morning calls) and -5 from 12:00 (fewer afternoon calls); shadow-logged live (parts.time_tilt), replayed here (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 21 alerts, 11 wins, 9 reached T1, +₹29,105; with the rule 11 alerts, 8 wins, 8 reached T1, +₹33,607.
- **Out-of-sample:** live 51 alerts, 26 wins, 20 reached T1, -₹11,289; with the rule 34 alerts, 19 wins, 16 reached T1, +₹7,665.
- Trade-off out-of-sample: drops 10 winner(s), avoids 14 loser(s), adds 3 winner(s) and 4 loser(s).
- Verdict: better by +₹18,954 out-of-sample; check the trade-off line before approving. One change per week.

### rsi_cap_65 - momentum earns no extra credit for RSI above 65 (calls) / below 35 (puts) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 0 alerts, 0 wins, 0 reached T1, ₹0.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 38 alerts, 20 wins, 16 reached T1, +₹1,666.
- Trade-off out-of-sample: drops 15 winner(s), avoids 17 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹8,290 out-of-sample; check the trade-off line before approving. One change per week.

### stretched_penalty_10 - stretched-trend penalty doubled (stocks): -10 instead of -5 (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 58 alerts, 30 wins, 24 reached T1, +₹9,240.
- Trade-off out-of-sample: drops 5 winner(s), avoids 7 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹716 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_bonus_10 - continuation profile bonus raised to +10 (from +6) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 76 alerts, 36 wins, 29 reached T1, -₹16,843.
- Trade-off out-of-sample: drops 3 winner(s), avoids 4 loser(s), adds 4 winner(s) and 9 loser(s).
- Verdict: worse by -₹26,799 out-of-sample; check the trade-off line before approving. One change per week.

### oi_must_agree - no alert unless open interest agrees with the trade (stocks) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 68 alerts, 33 wins, 26 reached T1, -₹7,754.
- Trade-off out-of-sample: drops 2 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹17,710 out-of-sample; check the trade-off line before approving. One change per week.

### move_1pct_with_trade - no stock alert unless the stock is already 1%+ in the trade's direction today (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 63 alerts, 32 wins, 26 reached T1, +₹1,072.
- Trade-off out-of-sample: drops 3 winner(s), avoids 4 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹8,883 out-of-sample; check the trade-off line before approving. One change per week.

### volume_credit_only_if_move_agrees - volume only earns its points when today's move agrees with the trade (high volume on a rally is no support for a put) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 69 alerts, 34 wins, 27 reached T1, -₹1,930.
- Trade-off out-of-sample: drops 1 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹11,886 out-of-sample; check the trade-off line before approving. One change per week.

### daily_price_vs_ema9 - no stock alert unless the stock's price is on the right side of its DAILY EMA9 (above for a call, below for a put); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 70 alerts, 35 wins, 28 reached T1, +₹9,956.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### daily_ema_gap_1pct - no stock alert unless the DAILY EMA9/EMA20 gap is at least 1% in the trade's direction (a real trend, not a thin one); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 59 alerts, 30 wins, 24 reached T1, +₹7,233.
- Trade-off out-of-sample: drops 5 winner(s), avoids 6 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹2,723 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_late_day - the continuation bonus counts only once the day's direction is established (entry 11:30 or later) and is raised there (+8 more); an early 'continuation' (first 2 hours) loses its +6 (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 68 alerts, 27 wins, 20 reached T1, -₹33,070.
- Trade-off out-of-sample: drops 10 winner(s), avoids 4 loser(s), adds 2 winner(s) and 10 loser(s).
- Verdict: worse by -₹43,025 out-of-sample; check the trade-off line before approving. One change per week.

### room_to_level_1pct - no alert unless there is at least 1% of room to the next support (put) / resistance (call) - the next level from the 20-day high/low, previous day high/low, pivots and round numbers; rows without levels pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 2 alerts, 1 wins, 1 reached T1, +₹1,928.
- Trade-off out-of-sample: drops 34 winner(s), avoids 34 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹8,028 out-of-sample; check the trade-off line before approving. One change per week.

### alert_score_73 - raise the alert score from 70 to 73 (the 70-72.9 band went 0 for 4 on 26-27 Nov) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 23 alerts, 14 wins, 12 reached T1, +₹18,223.
- Trade-off out-of-sample: drops 21 winner(s), avoids 26 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹8,267 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_with_trade - no stock alert unless NIFTY's move today agrees with the trade (a call needs NIFTY flat or up, a put needs it flat or down) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 70 alerts, 35 wins, 28 reached T1, +₹9,956.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### lift_nifty_gate - UNDO the live NIFTY-direction gate (4 Dec): shows what the gate blocks - positive 'better' here means the gate is costing money (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 21 alerts, 11 wins, 9 reached T1, +₹29,105; with the rule 43 alerts, 17 wins, 13 reached T1, -₹17,191.
- **Out-of-sample:** live 51 alerts, 26 wins, 20 reached T1, -₹11,289; with the rule 55 alerts, 28 wins, 22 reached T1, -₹4,560.
- Trade-off out-of-sample: drops 0 winner(s), avoids 1 loser(s), adds 2 winner(s) and 3 loser(s).
- Verdict: better by +₹6,729 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_flat_zone_0_2 - replace the strict NIFTY gate by one with a flat zone: a stock call needs NIFTY at -0.2% or better, a put needs NIFTY at +0.2% or lower (NIFTY within 0.2% of yesterday's close blocks nothing) (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 62 alerts, 35 wins, 27 reached T1, +₹51,251; with the rule 72 alerts, 38 wins, 29 reached T1, +₹25,510.
- **Out-of-sample:** live 10 alerts, 2 wins, 2 reached T1, -₹33,436; with the rule 10 alerts, 2 wins, 2 reached T1, -₹33,436.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (10 out-of-sample alerts; need about 30).

### no_chase_10 - no alert if the same stock and side was already tracked silently earlier today and the alert's premium is 10% or more above that first silent entry (the alert would be chasing a move that already happened: 0 of 4 such alerts reached T1 so far) (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 62 alerts, 35 wins, 27 reached T1, +₹51,251; with the rule 58 alerts, 33 wins, 27 reached T1, +₹62,354.
- **Out-of-sample:** live 10 alerts, 2 wins, 2 reached T1, -₹33,436; with the rule 10 alerts, 2 wins, 2 reached T1, -₹33,436.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (10 out-of-sample alerts; need about 30).

### early_threshold_65 - before 11:00 the alert score is 65 instead of 70 (the silent calls tracked 74 minutes earlier than the alert reached T1 more often); the NIFTY gate still applies; later in the day the score stays 70 (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 62 alerts, 35 wins, 27 reached T1, +₹51,251; with the rule 70 alerts, 38 wins, 31 reached T1, +₹24,144.
- **Out-of-sample:** live 10 alerts, 2 wins, 2 reached T1, -₹33,436; with the rule 11 alerts, 1 wins, 1 reached T1, -₹51,421.
- Trade-off out-of-sample: drops 2 winner(s), avoids 1 loser(s), adds 1 winner(s) and 3 loser(s).
- Verdict: **too early** (11 out-of-sample alerts; need about 30).

### momentum_part_min_60 - no alert unless the momentum part of the score is at least 60 (a thin daily trend cannot be carried over the line by volume alone); rows without score parts pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 62 alerts, 31 wins, 25 reached T1, +₹7,154.
- Trade-off out-of-sample: drops 4 winner(s), avoids 4 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹2,801 out-of-sample; check the trade-off line before approving. One change per week.

### min_premium_10 - no alert when the option premium is under Rs 10 (tiny premiums have big relative spreads and a stop worth only a few ticks) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 50 alerts, 23 wins, 18 reached T1, -₹20,321.
- Trade-off out-of-sample: drops 12 winner(s), avoids 8 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹30,276 out-of-sample; check the trade-off line before approving. One change per week.

### intraday_15m_must_agree - no alert unless the stock's 15-minute EMA9 vs EMA20 agrees with the trade (rows without intraday data pass) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 69 alerts, 34 wins, 27 reached T1, +₹5,740.
- Trade-off out-of-sample: drops 2 winner(s), avoids 0 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: worse by -₹4,215 out-of-sample; check the trade-off line before approving. One change per week.

### window_0950_1430 - alerts only between 09:50 and 14:30 (skip the opening half hour and the last stretch) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 70 alerts, 35 wins, 28 reached T1, +₹9,956; with the rule 63 alerts, 31 wins, 25 reached T1, +₹8,733.
- Trade-off out-of-sample: drops 5 winner(s), avoids 3 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: worse by -₹1,223 out-of-sample; check the trade-off line before approving. One change per week.
