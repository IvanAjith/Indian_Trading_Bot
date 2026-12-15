# Rule lab - candidates (cumulative)

## Candidate rules (the live rules do not change until the weekly meeting approves one)

Only out-of-sample days (after the candidate was proposed, clean data, live volume) count as evidence.

### no_alert_after_13 - no alert at 13:00 or later (silent tracking continues): alerts after 13:00 so far reached T1 3 of 25 times (proposed 2026-12-09)
- In-sample (shaped by these days, do not trust): live 49 alerts, 27 wins, 21 reached T1, +₹40,554; with the rule 35 alerts, 23 wins, 19 reached T1, +₹51,485.
- **Out-of-sample:** live 39 alerts, 14 wins, 11 reached T1, -₹61,443; with the rule 26 alerts, 9 wins, 6 reached T1, -₹62,738.
- Trade-off out-of-sample: drops 5 winner(s), avoids 8 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹1,295 out-of-sample; check the trade-off line before approving. One change per week.

### no_alert_after_14 - no alert at 14:00 or later (silent tracking continues) (proposed 2026-12-09)
- In-sample (shaped by these days, do not trust): live 49 alerts, 27 wins, 21 reached T1, +₹40,554; with the rule 42 alerts, 23 wins, 19 reached T1, +₹33,293.
- **Out-of-sample:** live 39 alerts, 14 wins, 11 reached T1, -₹61,443; with the rule 32 alerts, 12 wins, 9 reached T1, -₹63,845.
- Trade-off out-of-sample: drops 2 winner(s), avoids 5 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹2,402 out-of-sample; check the trade-off line before approving. One change per week.

### morning_only_before_12 - no alert at 12:00 or later (silent tracking continues); the afternoon entries reached Target 1 only 12-29% of the time vs 53% for 10:00-11:00 (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 21 alerts, 11 wins, 9 reached T1, +₹29,105; with the rule 8 alerts, 6 wins, 6 reached T1, +₹30,296.
- **Out-of-sample:** live 67 alerts, 30 wins, 23 reached T1, -₹49,994; with the rule 30 alerts, 17 wins, 15 reached T1, -₹3,578.
- Trade-off out-of-sample: drops 13 winner(s), avoids 24 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹46,416 out-of-sample; check the trade-off line before approving. One change per week.

### morning_window_10_11 - alerts only for entries 10:00-10:59 (the strongest hour so far; very few alerts, so a hint only) (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 21 alerts, 11 wins, 9 reached T1, +₹29,105; with the rule 5 alerts, 4 wins, 4 reached T1, +₹28,719.
- **Out-of-sample:** live 67 alerts, 30 wins, 23 reached T1, -₹49,994; with the rule 16 alerts, 10 wins, 10 reached T1, +₹15,082.
- Trade-off out-of-sample: drops 20 winner(s), avoids 31 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹65,076 out-of-sample; check the trade-off line before approving. One change per week.

### time_tilt_5 - score +5 for entries 10:00-11:59 (more morning calls) and -5 from 12:00 (fewer afternoon calls); shadow-logged live (parts.time_tilt), replayed here (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 21 alerts, 11 wins, 9 reached T1, +₹29,105; with the rule 11 alerts, 8 wins, 8 reached T1, +₹33,607.
- **Out-of-sample:** live 67 alerts, 30 wins, 23 reached T1, -₹49,994; with the rule 41 alerts, 21 wins, 18 reached T1, -₹19,548.
- Trade-off out-of-sample: drops 12 winner(s), avoids 22 loser(s), adds 3 winner(s) and 5 loser(s).
- Verdict: better by +₹30,446 out-of-sample; check the trade-off line before approving. One change per week.

### rsi_cap_65 - momentum earns no extra credit for RSI above 65 (calls) / below 35 (puts) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 0 alerts, 0 wins, 0 reached T1, ₹0.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 46 alerts, 21 wins, 16 reached T1, -₹37,328.
- Trade-off out-of-sample: drops 18 winner(s), avoids 22 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹8,579 out-of-sample; check the trade-off line before approving. One change per week.

### stretched_penalty_10 - stretched-trend penalty doubled (stocks): -10 instead of -5 (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 71 alerts, 33 wins, 26 reached T1, -₹27,929.
- Trade-off out-of-sample: drops 6 winner(s), avoids 9 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹820 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_bonus_10 - continuation profile bonus raised to +10 (from +6) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 92 alerts, 40 wins, 32 reached T1, -₹56,517.
- Trade-off out-of-sample: drops 3 winner(s), avoids 5 loser(s), adds 4 winner(s) and 10 loser(s).
- Verdict: worse by -₹27,768 out-of-sample; check the trade-off line before approving. One change per week.

### oi_must_agree - no alert unless open interest agrees with the trade (stocks) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 83 alerts, 37 wins, 29 reached T1, -₹44,604.
- Trade-off out-of-sample: drops 2 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹15,855 out-of-sample; check the trade-off line before approving. One change per week.

### move_1pct_with_trade - no stock alert unless the stock is already 1%+ in the trade's direction today (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 78 alerts, 36 wins, 29 reached T1, -₹36,820.
- Trade-off out-of-sample: drops 3 winner(s), avoids 5 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹8,070 out-of-sample; check the trade-off line before approving. One change per week.

### volume_credit_only_if_move_agrees - volume only earns its points when today's move agrees with the trade (high volume on a rally is no support for a put) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 85 alerts, 38 wins, 30 reached T1, -₹40,635.
- Trade-off out-of-sample: drops 1 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹11,886 out-of-sample; check the trade-off line before approving. One change per week.

### daily_price_vs_ema9 - no stock alert unless the stock's price is on the right side of its DAILY EMA9 (above for a call, below for a put); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 86 alerts, 39 wins, 31 reached T1, -₹28,749.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### daily_ema_gap_1pct - no stock alert unless the DAILY EMA9/EMA20 gap is at least 1% in the trade's direction (a real trend, not a thin one); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 71 alerts, 33 wins, 27 reached T1, -₹22,395.
- Trade-off out-of-sample: drops 6 winner(s), avoids 9 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹6,354 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_late_day - the continuation bonus counts only once the day's direction is established (entry 11:30 or later) and is raised there (+8 more); an early 'continuation' (first 2 hours) loses its +6 (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 83 alerts, 31 wins, 23 reached T1, -₹63,846.
- Trade-off out-of-sample: drops 10 winner(s), avoids 7 loser(s), adds 2 winner(s) and 12 loser(s).
- Verdict: worse by -₹35,097 out-of-sample; check the trade-off line before approving. One change per week.

### room_to_level_1pct - no alert unless there is at least 1% of room to the next support (put) / resistance (call) - the next level from the 20-day high/low, previous day high/low, pivots and round numbers; rows without levels pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 3 alerts, 2 wins, 2 reached T1, +₹10,053.
- Trade-off out-of-sample: drops 37 winner(s), avoids 46 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹38,802 out-of-sample; check the trade-off line before approving. One change per week.

### alert_score_73 - raise the alert score from 70 to 73 (the 70-72.9 band went 0 for 4 on 26-27 Nov) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 27 alerts, 15 wins, 13 reached T1, +₹9,508.
- Trade-off out-of-sample: drops 24 winner(s), avoids 35 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹38,257 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_with_trade - no stock alert unless NIFTY's move today agrees with the trade (a call needs NIFTY flat or up, a put needs it flat or down) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 86 alerts, 39 wins, 31 reached T1, -₹28,749.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### lift_nifty_gate - UNDO the live NIFTY-direction gate (4 Dec): shows what the gate blocks - positive 'better' here means the gate is costing money (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 21 alerts, 11 wins, 9 reached T1, +₹29,105; with the rule 43 alerts, 17 wins, 13 reached T1, -₹17,191.
- **Out-of-sample:** live 67 alerts, 30 wins, 23 reached T1, -₹49,994; with the rule 72 alerts, 32 wins, 25 reached T1, -₹49,007.
- Trade-off out-of-sample: drops 0 winner(s), avoids 1 loser(s), adds 2 winner(s) and 4 loser(s).
- Verdict: better by +₹987 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_flat_zone_0_2 - replace the strict NIFTY gate by one with a flat zone: a stock call needs NIFTY at -0.2% or better, a put needs NIFTY at +0.2% or lower (NIFTY within 0.2% of yesterday's close blocks nothing) (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 62 alerts, 35 wins, 27 reached T1, +₹51,251; with the rule 72 alerts, 38 wins, 29 reached T1, +₹25,510.
- **Out-of-sample:** live 26 alerts, 6 wins, 5 reached T1, -₹72,141; with the rule 27 alerts, 6 wins, 5 reached T1, -₹77,883.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 1 loser(s).
- Verdict: **too early** (27 out-of-sample alerts; need about 30).

### nifty_dead_zone_0_1 - no stock alert while NIFTY is flat: a call needs NIFTY at +0.1% or better and a put at -0.1% or lower (the strict gate lets a call through at +0.01% and a put at -0.01%; stock alerts with NIFTY within 0.1% of flat reached T1 3 of 12 times, Plan A -17,617) (proposed 2026-12-14)
- In-sample (shaped by these days, do not trust): live 72 alerts, 37 wins, 29 reached T1, +₹17,816; with the rule 54 alerts, 31 wins, 25 reached T1, +₹56,264.
- **Out-of-sample:** live 16 alerts, 4 wins, 3 reached T1, -₹38,705; with the rule 6 alerts, 2 wins, 1 reached T1, -₹17,589.
- Trade-off out-of-sample: drops 2 winner(s), avoids 8 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (16 out-of-sample alerts; need about 30).

### nifty_dead_zone_0_2 - same as nifty_dead_zone_0_1 with a 0.2% dead zone (stock alerts with NIFTY 0.1-0.2% from flat also did badly: 2 of 8 reached T1) (proposed 2026-12-14)
- In-sample (shaped by these days, do not trust): live 72 alerts, 37 wins, 29 reached T1, +₹17,816; with the rule 43 alerts, 26 wins, 22 reached T1, +₹62,768.
- **Out-of-sample:** live 16 alerts, 4 wins, 3 reached T1, -₹38,705; with the rule 3 alerts, 1 wins, 1 reached T1, -₹13,801.
- Trade-off out-of-sample: drops 3 winner(s), avoids 10 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (16 out-of-sample alerts; need about 30).

### no_chase_10 - no alert if the same stock and side was already tracked silently earlier today and the alert's premium is 10% or more above that first silent entry (the alert would be chasing a move that already happened: 0 of 4 such alerts reached T1 so far) (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 62 alerts, 35 wins, 27 reached T1, +₹51,251; with the rule 58 alerts, 33 wins, 27 reached T1, +₹62,354.
- **Out-of-sample:** live 26 alerts, 6 wins, 5 reached T1, -₹72,141; with the rule 23 alerts, 6 wins, 5 reached T1, -₹61,577.
- Trade-off out-of-sample: drops 0 winner(s), avoids 3 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (26 out-of-sample alerts; need about 30).

### early_threshold_65 - before 11:00 the alert score is 65 instead of 70 (the silent calls tracked 74 minutes earlier than the alert reached T1 more often); the NIFTY gate still applies; later in the day the score stays 70 (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 62 alerts, 35 wins, 27 reached T1, +₹51,251; with the rule 70 alerts, 38 wins, 31 reached T1, +₹24,144.
- **Out-of-sample:** live 26 alerts, 6 wins, 5 reached T1, -₹72,141; with the rule 28 alerts, 5 wins, 4 reached T1, -₹93,638.
- Trade-off out-of-sample: drops 2 winner(s), avoids 1 loser(s), adds 1 winner(s) and 4 loser(s).
- Verdict: **too early** (28 out-of-sample alerts; need about 30).

### momentum_part_min_60 - no alert unless the momentum part of the score is at least 60 (a thin daily trend cannot be carried over the line by volume alone); rows without score parts pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 75 alerts, 34 wins, 28 reached T1, -₹23,334.
- Trade-off out-of-sample: drops 5 winner(s), avoids 6 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹5,415 out-of-sample; check the trade-off line before approving. One change per week.

### min_premium_10 - no alert when the option premium is under Rs 10 (tiny premiums have big relative spreads and a stop worth only a few ticks) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 62 alerts, 25 wins, 19 reached T1, -₹53,364.
- Trade-off out-of-sample: drops 14 winner(s), avoids 10 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹24,614 out-of-sample; check the trade-off line before approving. One change per week.

### intraday_15m_must_agree - no alert unless the stock's 15-minute EMA9 vs EMA20 agrees with the trade (rows without intraday data pass) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 85 alerts, 38 wins, 30 reached T1, -₹32,965.
- Trade-off out-of-sample: drops 2 winner(s), avoids 0 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: worse by -₹4,215 out-of-sample; check the trade-off line before approving. One change per week.

### window_0950_1430 - alerts only between 09:50 and 14:30 (skip the opening half hour and the last stretch) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 2 alerts, 2 wins, 1 reached T1, +₹7,860; with the rule 2 alerts, 2 wins, 1 reached T1, +₹7,860.
- **Out-of-sample:** live 86 alerts, 39 wins, 31 reached T1, -₹28,749; with the rule 77 alerts, 35 wins, 28 reached T1, -₹21,814.
- Trade-off out-of-sample: drops 5 winner(s), avoids 5 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: better by +₹6,936 out-of-sample; check the trade-off line before approving. One change per week.
