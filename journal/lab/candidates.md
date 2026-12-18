# Rule lab - candidates (cumulative)

## Candidate rules (the live rules do not change until the weekly meeting approves one)

Only out-of-sample days (after the candidate was proposed, clean data, live volume) count as evidence.

### no_alert_after_13 - no alert at 13:00 or later (silent tracking continues): alerts after 13:00 so far reached T1 3 of 25 times (proposed 2026-12-09)
- In-sample (shaped by these days, do not trust): live 31 alerts, 19 wins, 17 reached T1, +₹57,292; with the rule 23 alerts, 18 wins, 16 reached T1, +₹68,134.
- **Out-of-sample:** live 36 alerts, 19 wins, 16 reached T1, -₹24,546; with the rule 26 alerts, 14 wins, 12 reached T1, -₹22,812.
- Trade-off out-of-sample: drops 5 winner(s), avoids 5 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹1,734 out-of-sample; check the trade-off line before approving. One change per week.

### no_alert_after_14 - no alert at 14:00 or later (silent tracking continues) (proposed 2026-12-09)
- In-sample (shaped by these days, do not trust): live 31 alerts, 19 wins, 17 reached T1, +₹57,292; with the rule 27 alerts, 18 wins, 16 reached T1, +₹55,653.
- **Out-of-sample:** live 36 alerts, 19 wins, 16 reached T1, -₹24,546; with the rule 31 alerts, 17 wins, 15 reached T1, -₹23,704.
- Trade-off out-of-sample: drops 2 winner(s), avoids 3 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹842 out-of-sample; check the trade-off line before approving. One change per week.

### morning_only_before_12 - no alert at 12:00 or later (silent tracking continues); the afternoon entries reached Target 1 only 12-29% of the time vs 53% for 10:00-11:00 (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 16 alerts, 8 wins, 7 reached T1, +₹21,813; with the rule 5 alerts, 4 wins, 4 reached T1, +₹20,699.
- **Out-of-sample:** live 51 alerts, 30 wins, 26 reached T1, +₹10,933; with the rule 30 alerts, 20 wins, 18 reached T1, +₹18,967.
- Trade-off out-of-sample: drops 10 winner(s), avoids 11 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹8,034 out-of-sample; check the trade-off line before approving. One change per week.

### morning_window_10_11 - alerts only for entries 10:00-10:59 (the strongest hour so far; very few alerts, so a hint only) (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 16 alerts, 8 wins, 7 reached T1, +₹21,813; with the rule 4 alerts, 3 wins, 3 reached T1, +₹20,238.
- **Out-of-sample:** live 51 alerts, 30 wins, 26 reached T1, +₹10,933; with the rule 11 alerts, 9 wins, 9 reached T1, +₹31,280.
- Trade-off out-of-sample: drops 21 winner(s), avoids 19 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹20,347 out-of-sample; check the trade-off line before approving. One change per week.

### time_tilt_5 - score +5 for entries 10:00-11:59 (more morning calls) and -5 from 12:00 (fewer afternoon calls); shadow-logged live (parts.time_tilt), replayed here (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 16 alerts, 8 wins, 7 reached T1, +₹21,813; with the rule 7 alerts, 5 wins, 5 reached T1, +₹15,895.
- **Out-of-sample:** live 51 alerts, 30 wins, 26 reached T1, +₹10,933; with the rule 39 alerts, 24 wins, 22 reached T1, +₹8,267.
- Trade-off out-of-sample: drops 9 winner(s), avoids 9 loser(s), adds 3 winner(s) and 3 loser(s).
- Verdict: worse by -₹2,666 out-of-sample; check the trade-off line before approving. One change per week.

### rsi_cap_65 - momentum earns no extra credit for RSI above 65 (calls) / below 35 (puts) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 0 alerts, 0 wins, 0 reached T1, ₹0.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 34 alerts, 19 wins, 15 reached T1, +₹6,832.
- Trade-off out-of-sample: drops 18 winner(s), avoids 14 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹18,575 out-of-sample; check the trade-off line before approving. One change per week.

### stretched_penalty_10 - stretched-trend penalty doubled (stocks): -10 instead of -5 (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 52 alerts, 28 wins, 23 reached T1, +₹11,704.
- Trade-off out-of-sample: drops 9 winner(s), avoids 5 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹13,702 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_bonus_10 - continuation profile bonus raised to +10 (from +6) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 73 alerts, 38 wins, 33 reached T1, +₹430.
- Trade-off out-of-sample: drops 1 winner(s), avoids 1 loser(s), adds 2 winner(s) and 7 loser(s).
- Verdict: worse by -₹24,977 out-of-sample; check the trade-off line before approving. One change per week.

### oi_must_agree - no alert unless open interest agrees with the trade (stocks) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 63 alerts, 35 wins, 30 reached T1, +₹13,372.
- Trade-off out-of-sample: drops 2 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹12,034 out-of-sample; check the trade-off line before approving. One change per week.

### move_1pct_with_trade - no stock alert unless the stock is already 1%+ in the trade's direction today (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 58 alerts, 33 wins, 30 reached T1, +₹26,465.
- Trade-off out-of-sample: drops 4 winner(s), avoids 4 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹1,059 out-of-sample; check the trade-off line before approving. One change per week.

### volume_credit_only_if_move_agrees - volume only earns its points when today's move agrees with the trade (high volume on a rally is no support for a put) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 64 alerts, 36 wins, 31 reached T1, +₹19,196.
- Trade-off out-of-sample: drops 1 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹6,210 out-of-sample; check the trade-off line before approving. One change per week.

### daily_price_vs_ema9 - no stock alert unless the stock's price is on the right side of its DAILY EMA9 (above for a call, below for a put); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 66 alerts, 37 wins, 32 reached T1, +₹25,406.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### daily_ema_gap_1pct - no stock alert unless the DAILY EMA9/EMA20 gap is at least 1% in the trade's direction (a real trend, not a thin one); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 57 alerts, 33 wins, 29 reached T1, +₹28,489.
- Trade-off out-of-sample: drops 4 winner(s), avoids 5 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹3,083 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_late_day - the continuation bonus counts only once the day's direction is established (entry 11:30 or later) and is raised there (+8 more); an early 'continuation' (first 2 hours) loses its +6 (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 75 alerts, 35 wins, 28 reached T1, -₹17,494.
- Trade-off out-of-sample: drops 7 winner(s), avoids 3 loser(s), adds 5 winner(s) and 14 loser(s).
- Verdict: worse by -₹42,901 out-of-sample; check the trade-off line before approving. One change per week.

### room_to_level_1pct - no alert unless there is at least 1% of room to the next support (put) / resistance (call) - the next level from the 20-day high/low, previous day high/low, pivots and round numbers; rows without levels pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 2 alerts, 1 wins, 1 reached T1, +₹1,928.
- Trade-off out-of-sample: drops 36 winner(s), avoids 28 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹23,478 out-of-sample; check the trade-off line before approving. One change per week.

### alert_score_73 - raise the alert score from 70 to 73 (the 70-72.9 band went 0 for 4 on 26-27 Nov) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 21 alerts, 16 wins, 15 reached T1, +₹38,371.
- Trade-off out-of-sample: drops 21 winner(s), avoids 24 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: better by +₹12,964 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_with_trade - no stock alert unless NIFTY's move today agrees with the trade (a call needs NIFTY flat or up, a put needs it flat or down) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 66 alerts, 37 wins, 32 reached T1, +₹25,406.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### lift_nifty_gate - UNDO the live NIFTY-direction gate (4 Dec): shows what the gate blocks - positive 'better' here means the gate is costing money (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 16 alerts, 8 wins, 7 reached T1, +₹21,813; with the rule 43 alerts, 17 wins, 13 reached T1, -₹17,191.
- **Out-of-sample:** live 51 alerts, 30 wins, 26 reached T1, +₹10,933; with the rule 101 alerts, 47 wins, 39 reached T1, -₹65,885.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 17 winner(s) and 33 loser(s).
- Verdict: worse by -₹76,818 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_flat_zone_0_2 - replace the strict NIFTY gate by one with a flat zone: a stock call needs NIFTY at -0.2% or better, a put needs NIFTY at +0.2% or lower (NIFTY within 0.2% of yesterday's close blocks nothing) (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 41 alerts, 26 wins, 22 reached T1, +₹71,836; with the rule 72 alerts, 38 wins, 29 reached T1, +₹25,510.
- **Out-of-sample:** live 26 alerts, 12 wins, 11 reached T1, -₹39,090; with the rule 49 alerts, 18 wins, 16 reached T1, -₹90,866.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 6 winner(s) and 17 loser(s).
- Verdict: worse by -₹51,777 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_dead_zone_0_1 - no stock alert while NIFTY is flat: a call needs NIFTY at +0.1% or better and a put at -0.1% or lower (the strict gate lets a call through at +0.01% and a put at -0.01%; stock alerts with NIFTY within 0.1% of flat reached T1 3 of 12 times, Plan A -17,617) (proposed 2026-12-14)
- In-sample (shaped by these days, do not trust): live 43 alerts, 26 wins, 22 reached T1, +₹62,768; with the rule 54 alerts, 31 wins, 25 reached T1, +₹56,264.
- **Out-of-sample:** live 24 alerts, 12 wins, 11 reached T1, -₹30,022; with the rule 27 alerts, 13 wins, 11 reached T1, -₹33,810.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 1 winner(s) and 2 loser(s).
- Verdict: **too early** (27 out-of-sample alerts; need about 30).

### nifty_dead_zone_0_2 - same as nifty_dead_zone_0_1 with a 0.2% dead zone (stock alerts with NIFTY 0.1-0.2% from flat also did badly: 2 of 8 reached T1) (proposed 2026-12-14)
- In-sample (shaped by these days, do not trust): live 43 alerts, 26 wins, 22 reached T1, +₹62,768; with the rule 43 alerts, 26 wins, 22 reached T1, +₹62,768.
- **Out-of-sample:** live 24 alerts, 12 wins, 11 reached T1, -₹30,022; with the rule 24 alerts, 12 wins, 11 reached T1, -₹30,022.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (24 out-of-sample alerts; need about 30).

### no_chop_day_0_1 - no stock alert once NIFTY has already been both +0.1% and -0.1% versus yesterday's close earlier today (a whipsaw day; alerts after such swings reached T1 12 of 48 times, Plan A -80,892, against 19 of 38 on calm days; found after the fact, 12 days) (proposed 2026-12-15)
- In-sample (shaped by these days, do not trust): live 46 alerts, 27 wins, 23 reached T1, +₹48,967; with the rule 28 alerts, 19 wins, 16 reached T1, +₹69,198.
- **Out-of-sample:** live 21 alerts, 11 wins, 10 reached T1, -₹16,221; with the rule 11 alerts, 4 wins, 3 reached T1, -₹27,668.
- Trade-off out-of-sample: drops 7 winner(s), avoids 3 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (21 out-of-sample alerts; need about 30).

### dead_zone_0_2_no_chop - both ideas together: NIFTY at least 0.2% away from flat in the trade's direction AND no whipsaw so far today (replay 12 days: 27 alerts) (proposed 2026-12-15)
- In-sample (shaped by these days, do not trust): live 46 alerts, 27 wins, 23 reached T1, +₹48,967; with the rule 28 alerts, 19 wins, 16 reached T1, +₹69,198.
- **Out-of-sample:** live 21 alerts, 11 wins, 10 reached T1, -₹16,221; with the rule 11 alerts, 4 wins, 3 reached T1, -₹27,668.
- Trade-off out-of-sample: drops 7 winner(s), avoids 3 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (21 out-of-sample alerts; need about 30).

### strict_gate_no_dead_zone - the OLD live gate (strict sign of NIFTY, no dead zone) - kept as a candidate so the lab keeps measuring what the 0.2% dead zone (live from 16 Dec) adds or costs (proposed 2026-12-16)
- In-sample (shaped by these days, do not trust): live 53 alerts, 29 wins, 24 reached T1, +₹25,652; with the rule 95 alerts, 43 wins, 33 reached T1, -₹44,205.
- **Out-of-sample:** live 14 alerts, 9 wins, 9 reached T1, +₹7,094; with the rule 14 alerts, 9 wins, 9 reached T1, +₹7,094.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (14 out-of-sample alerts; need about 30).

### no_chase_10 - no alert if the same stock and side was already tracked silently earlier today and the alert's premium is 10% or more above that first silent entry (the alert would be chasing a move that already happened: 0 of 4 such alerts reached T1 so far) (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 41 alerts, 26 wins, 22 reached T1, +₹71,836; with the rule 39 alerts, 24 wins, 22 reached T1, +₹69,964.
- **Out-of-sample:** live 26 alerts, 12 wins, 11 reached T1, -₹39,090; with the rule 21 alerts, 8 wins, 7 reached T1, -₹44,278.
- Trade-off out-of-sample: drops 4 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (26 out-of-sample alerts; need about 30).

### early_threshold_65 - before 11:00 the alert score is 65 instead of 70 (the silent calls tracked 74 minutes earlier than the alert reached T1 more often); the NIFTY gate still applies; later in the day the score stays 70 (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 41 alerts, 26 wins, 22 reached T1, +₹71,836; with the rule 48 alerts, 28 wins, 24 reached T1, +₹35,749.
- **Out-of-sample:** live 26 alerts, 12 wins, 11 reached T1, -₹39,090; with the rule 28 alerts, 14 wins, 13 reached T1, -₹27,096.
- Trade-off out-of-sample: drops 2 winner(s), avoids 2 loser(s), adds 4 winner(s) and 2 loser(s).
- Verdict: **too early** (28 out-of-sample alerts; need about 30).

### momentum_part_min_60 - no alert unless the momentum part of the score is at least 60 (a thin daily trend cannot be carried over the line by volume alone); rows without score parts pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 62 alerts, 35 wins, 31 reached T1, +₹23,624.
- Trade-off out-of-sample: drops 2 winner(s), avoids 2 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹1,783 out-of-sample; check the trade-off line before approving. One change per week.

### min_premium_10 - no alert when the option premium is under Rs 10 (tiny premiums have big relative spreads and a stop worth only a few ticks) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 44 alerts, 26 wins, 23 reached T1, +₹24,654.
- Trade-off out-of-sample: drops 11 winner(s), avoids 11 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹752 out-of-sample; check the trade-off line before approving. One change per week.

### intraday_15m_must_agree - no alert unless the stock's 15-minute EMA9 vs EMA20 agrees with the trade (rows without intraday data pass) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 65 alerts, 36 wins, 31 reached T1, +₹21,191.
- Trade-off out-of-sample: drops 2 winner(s), avoids 0 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: worse by -₹4,215 out-of-sample; check the trade-off line before approving. One change per week.

### window_0950_1430 - alerts only between 09:50 and 14:30 (skip the opening half hour and the last stretch) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 66 alerts, 37 wins, 32 reached T1, +₹25,406; with the rule 59 alerts, 34 wins, 29 reached T1, +₹34,804.
- Trade-off out-of-sample: drops 4 winner(s), avoids 4 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: better by +₹9,398 out-of-sample; check the trade-off line before approving. One change per week.
