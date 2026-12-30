# Rule lab - candidates (cumulative)

## Candidate rules (the live rules do not change until the weekly meeting approves one)

Only out-of-sample days (after the candidate was proposed, clean data, live volume) count as evidence.

### no_alert_after_13 - no alert at 13:00 or later (silent tracking continues): alerts after 13:00 so far reached T1 3 of 25 times (proposed 2026-12-09)
- In-sample (shaped by these days, do not trust): live 19 alerts, 15 wins, 14 reached T1, +₹59,431; with the rule 19 alerts, 15 wins, 14 reached T1, +₹59,431.
- **Out-of-sample:** live 36 alerts, 29 wins, 27 reached T1, +₹70,894; with the rule 26 alerts, 20 wins, 20 reached T1, +₹41,268.
- Trade-off out-of-sample: drops 9 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹29,626 out-of-sample; check the trade-off line before approving. One change per week.

### no_alert_after_14 - no alert at 14:00 or later (silent tracking continues) (proposed 2026-12-09)
- In-sample (shaped by these days, do not trust): live 19 alerts, 15 wins, 14 reached T1, +₹59,431; with the rule 19 alerts, 15 wins, 14 reached T1, +₹59,431.
- **Out-of-sample:** live 36 alerts, 29 wins, 27 reached T1, +₹70,894; with the rule 36 alerts, 29 wins, 27 reached T1, +₹70,894.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### morning_only_before_12 - no alert at 12:00 or later (silent tracking continues); the afternoon entries reached Target 1 only 12-29% of the time vs 53% for 10:00-11:00 (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 5 reached T1, +₹23,285; with the rule 4 alerts, 3 wins, 3 reached T1, +₹12,567.
- **Out-of-sample:** live 49 alerts, 39 wins, 36 reached T1, +₹107,041; with the rule 26 alerts, 22 wins, 21 reached T1, +₹55,074.
- Trade-off out-of-sample: drops 17 winner(s), avoids 6 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹51,966 out-of-sample; check the trade-off line before approving. One change per week.

### morning_window_10_11 - alerts only for entries 10:00-10:59 (the strongest hour so far; very few alerts, so a hint only) (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 5 reached T1, +₹23,285; with the rule 4 alerts, 3 wins, 3 reached T1, +₹20,238.
- **Out-of-sample:** live 49 alerts, 39 wins, 36 reached T1, +₹107,041; with the rule 13 alerts, 11 wins, 11 reached T1, +₹35,321.
- Trade-off out-of-sample: drops 28 winner(s), avoids 8 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹71,720 out-of-sample; check the trade-off line before approving. One change per week.

### time_tilt_5 - score +5 for entries 10:00-11:59 (more morning calls) and -5 from 12:00 (fewer afternoon calls); shadow-logged live (parts.time_tilt), replayed here (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 5 reached T1, +₹23,285; with the rule 4 alerts, 3 wins, 3 reached T1, +₹12,567.
- **Out-of-sample:** live 49 alerts, 39 wins, 36 reached T1, +₹107,041; with the rule 34 alerts, 29 wins, 27 reached T1, +₹87,146.
- Trade-off out-of-sample: drops 11 winner(s), avoids 5 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: worse by -₹19,894 out-of-sample; check the trade-off line before approving. One change per week.

### rsi_cap_65 - momentum earns no extra credit for RSI above 65 (calls) / below 35 (puts) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 0 alerts, 0 wins, 0 reached T1, ₹0.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 34 alerts, 25 wins, 23 reached T1, +₹58,010.
- Trade-off out-of-sample: drops 18 winner(s), avoids 2 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹64,975 out-of-sample; check the trade-off line before approving. One change per week.

### stretched_penalty_10 - stretched-trend penalty doubled (stocks): -10 instead of -5 (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 44 alerts, 34 wins, 32 reached T1, +₹99,134.
- Trade-off out-of-sample: drops 9 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹23,852 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_bonus_10 - continuation profile bonus raised to +10 (from +6) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 54 alerts, 43 wins, 40 reached T1, +₹122,986.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### oi_must_agree - no alert unless open interest agrees with the trade (stocks) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 50 alerts, 41 wins, 38 reached T1, +₹111,384.
- Trade-off out-of-sample: drops 2 winner(s), avoids 2 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹11,602 out-of-sample; check the trade-off line before approving. One change per week.

### move_1pct_with_trade - no stock alert unless the stock is already 1%+ in the trade's direction today (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 49 alerts, 38 wins, 35 reached T1, +₹91,672.
- Trade-off out-of-sample: drops 5 winner(s), avoids 2 loser(s), adds 0 winner(s) and 2 loser(s).
- Verdict: worse by -₹31,314 out-of-sample; check the trade-off line before approving. One change per week.

### volume_credit_only_if_move_agrees - volume only earns its points when today's move agrees with the trade (high volume on a rally is no support for a put) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 52 alerts, 42 wins, 39 reached T1, +₹116,776.
- Trade-off out-of-sample: drops 1 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹6,210 out-of-sample; check the trade-off line before approving. One change per week.

### daily_price_vs_ema9 - no stock alert unless the stock's price is on the right side of its DAILY EMA9 (above for a call, below for a put); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 54 alerts, 43 wins, 40 reached T1, +₹122,986.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### daily_ema_gap_1pct - no stock alert unless the DAILY EMA9/EMA20 gap is at least 1% in the trade's direction (a real trend, not a thin one); rows without the data pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 48 alerts, 38 wins, 35 reached T1, +₹113,034.
- Trade-off out-of-sample: drops 5 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹9,951 out-of-sample; check the trade-off line before approving. One change per week.

### continuation_late_day - the continuation bonus counts only once the day's direction is established (entry 11:30 or later) and is raised there (+8 more); an early 'continuation' (first 2 hours) loses its +6 (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 53 alerts, 41 wins, 38 reached T1, +₹121,226.
- Trade-off out-of-sample: drops 3 winner(s), avoids 0 loser(s), adds 1 winner(s) and 1 loser(s).
- Verdict: worse by -₹1,760 out-of-sample; check the trade-off line before approving. One change per week.

### room_to_level_1pct - no alert unless there is at least 1% of room to the next support (put) / resistance (call) - the next level from the 20-day high/low, previous day high/low, pivots and round numbers; rows without levels pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 0 alerts, 0 wins, 0 reached T1, ₹0.
- Trade-off out-of-sample: drops 43 winner(s), avoids 11 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹122,986 out-of-sample; check the trade-off line before approving. One change per week.

### alert_score_73 - raise the alert score from 70 to 73 (the 70-72.9 band went 0 for 4 on 26-27 Nov) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 33 alerts, 28 wins, 27 reached T1, +₹91,950.
- Trade-off out-of-sample: drops 15 winner(s), avoids 6 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹31,036 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_with_trade - no stock alert unless NIFTY's move today agrees with the trade (a call needs NIFTY flat or up, a put needs it flat or down) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 54 alerts, 43 wins, 40 reached T1, +₹122,986.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### lift_nifty_gate - UNDO the live NIFTY-direction gate (4 Dec): shows what the gate blocks - positive 'better' here means the gate is costing money (proposed 2026-12-04)
- In-sample (shaped by these days, do not trust): live 6 alerts, 5 wins, 5 reached T1, +₹23,285; with the rule 11 alerts, 6 wins, 6 reached T1, +₹10,769.
- **Out-of-sample:** live 49 alerts, 39 wins, 36 reached T1, +₹107,041; with the rule 68 alerts, 47 wins, 43 reached T1, +₹82,295.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 8 winner(s) and 11 loser(s).
- Verdict: worse by -₹24,746 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_flat_zone_0_2 - replace the strict NIFTY gate by one with a flat zone: a stock call needs NIFTY at -0.2% or better, a put needs NIFTY at +0.2% or lower (NIFTY within 0.2% of yesterday's close blocks nothing) (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 22 alerts, 17 wins, 16 reached T1, +₹59,274; with the rule 29 alerts, 21 wins, 19 reached T1, +₹65,956.
- **Out-of-sample:** live 33 alerts, 27 wins, 25 reached T1, +₹71,052; with the rule 39 alerts, 28 wins, 26 reached T1, +₹46,316.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 1 winner(s) and 5 loser(s).
- Verdict: worse by -₹24,736 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_dead_zone_0_1 - no stock alert while NIFTY is flat: a call needs NIFTY at +0.1% or better and a put at -0.1% or lower (the strict gate lets a call through at +0.01% and a put at -0.01%; stock alerts with NIFTY within 0.1% of flat reached T1 3 of 12 times, Plan A -17,617) (proposed 2026-12-14)
- In-sample (shaped by these days, do not trust): live 22 alerts, 17 wins, 16 reached T1, +₹59,274; with the rule 24 alerts, 18 wins, 16 reached T1, +₹57,136.
- **Out-of-sample:** live 33 alerts, 27 wins, 25 reached T1, +₹71,052; with the rule 33 alerts, 27 wins, 25 reached T1, +₹71,052.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### nifty_dead_zone_0_2 - same as nifty_dead_zone_0_1 with a 0.2% dead zone (stock alerts with NIFTY 0.1-0.2% from flat also did badly: 2 of 8 reached T1) (proposed 2026-12-14)
- In-sample (shaped by these days, do not trust): live 22 alerts, 17 wins, 16 reached T1, +₹59,274; with the rule 22 alerts, 17 wins, 16 reached T1, +₹59,274.
- **Out-of-sample:** live 33 alerts, 27 wins, 25 reached T1, +₹71,052; with the rule 33 alerts, 27 wins, 25 reached T1, +₹71,052.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### no_chop_day_0_1 - no stock alert once NIFTY has already been both +0.1% and -0.1% versus yesterday's close earlier today (a whipsaw day; alerts after such swings reached T1 12 of 48 times, Plan A -80,892, against 19 of 38 on calm days; found after the fact, 12 days) (proposed 2026-12-15)
- In-sample (shaped by these days, do not trust): live 23 alerts, 17 wins, 16 reached T1, +₹53,356; with the rule 17 alerts, 14 wins, 13 reached T1, +₹58,702.
- **Out-of-sample:** live 32 alerts, 27 wins, 25 reached T1, +₹76,970; with the rule 17 alerts, 13 wins, 13 reached T1, +₹12,563.
- Trade-off out-of-sample: drops 14 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹64,407 out-of-sample; check the trade-off line before approving. One change per week.

### dead_zone_0_2_no_chop - both ideas together: NIFTY at least 0.2% away from flat in the trade's direction AND no whipsaw so far today (replay 12 days: 27 alerts) (proposed 2026-12-15)
- In-sample (shaped by these days, do not trust): live 23 alerts, 17 wins, 16 reached T1, +₹53,356; with the rule 17 alerts, 14 wins, 13 reached T1, +₹58,702.
- **Out-of-sample:** live 32 alerts, 27 wins, 25 reached T1, +₹76,970; with the rule 17 alerts, 13 wins, 13 reached T1, +₹12,563.
- Trade-off out-of-sample: drops 14 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹64,407 out-of-sample; check the trade-off line before approving. One change per week.

### stale_volume_block_10 - no stock alert when the volume ratio is above 10x the 20-day average (a 32x reading 9 minutes after the open on 21 Dec, ADANIENT, was almost certainly a stale or cached volume figure; only 2 rows in 17 days ever read above 10x) (proposed 2026-12-22)
- In-sample (shaped by these days, do not trust): live 38 alerts, 29 wins, 28 reached T1, +₹76,730; with the rule 38 alerts, 29 wins, 28 reached T1, +₹76,730.
- **Out-of-sample:** live 17 alerts, 15 wins, 13 reached T1, +₹53,595; with the rule 17 alerts, 15 wins, 13 reached T1, +₹53,595.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (17 out-of-sample alerts; need about 30).

### stale_volume_neutral_10 - when the volume ratio is above 10x the volume part of the score is replaced by a neutral 40 (instead of 100); the trade can still alert if it clears 70 without that volume credit (proposed 2026-12-22)
- In-sample (shaped by these days, do not trust): live 38 alerts, 29 wins, 28 reached T1, +₹76,730; with the rule 38 alerts, 29 wins, 28 reached T1, +₹76,730.
- **Out-of-sample:** live 17 alerts, 15 wins, 13 reached T1, +₹53,595; with the rule 17 alerts, 15 wins, 13 reached T1, +₹53,595.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (17 out-of-sample alerts; need about 30).

### quality_vol_08 - stock alerts need volume_ratio >= 0.8 (alerts with weak volume reached T1 24% in both halves of the data, avg return -6%) (proposed 2026-12-18)
- In-sample (shaped by these days, do not trust): live 32 alerts, 24 wins, 23 reached T1, +₹66,182; with the rule 32 alerts, 24 wins, 23 reached T1, +₹66,182.
- **Out-of-sample:** live 23 alerts, 20 wins, 18 reached T1, +₹64,144; with the rule 23 alerts, 20 wins, 18 reached T1, +₹64,144.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (23 out-of-sample alerts; need about 30).

### quality_vol_no_short_buildup - volume_ratio >= 0.8 AND open interest not 'short buildup' (nearly all put alerts: short-buildup alerts reached T1 21% vs calls with long buildup 39%; replay 18 Dec: 36 alerts, T1 64%) (proposed 2026-12-18)
- In-sample (shaped by these days, do not trust): live 32 alerts, 24 wins, 23 reached T1, +₹66,182; with the rule 30 alerts, 22 wins, 21 reached T1, +₹64,891.
- **Out-of-sample:** live 23 alerts, 20 wins, 18 reached T1, +₹64,144; with the rule 2 alerts, 1 wins, 1 reached T1, +₹1,996.
- Trade-off out-of-sample: drops 19 winner(s), avoids 2 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (23 out-of-sample alerts; need about 30).

### quality_vol_morning_calls_or_strong_put - the quality filter: volume_ratio >= 0.8, entry before 13:00, and a put only when NIFTY is at least 0.5% down (calls need the live NIFTY +0.2% rule). Replay 26 Nov-18 Dec: about 30 alerts, T1 67%, profit 6% of invested vs 1.6% live; in-sample, judge on new days (proposed 2026-12-18)
- In-sample (shaped by these days, do not trust): live 32 alerts, 24 wins, 23 reached T1, +₹66,182; with the rule 29 alerts, 22 wins, 21 reached T1, +₹67,217.
- **Out-of-sample:** live 23 alerts, 20 wins, 18 reached T1, +₹64,144; with the rule 16 alerts, 13 wins, 13 reached T1, +₹33,482.
- Trade-off out-of-sample: drops 7 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: **too early** (23 out-of-sample alerts; need about 30).

### strict_gate_no_dead_zone - the OLD live gate (strict sign of NIFTY, no dead zone) - kept as a candidate so the lab keeps measuring what the 0.2% dead zone (live from 16 Dec) adds or costs (proposed 2026-12-16)
- In-sample (shaped by these days, do not trust): live 25 alerts, 18 wins, 17 reached T1, +₹48,777; with the rule 35 alerts, 22 wins, 20 reached T1, +₹35,706.
- **Out-of-sample:** live 30 alerts, 26 wins, 24 reached T1, +₹81,549; with the rule 30 alerts, 26 wins, 24 reached T1, +₹81,549.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by ₹0 out-of-sample; check the trade-off line before approving. One change per week.

### no_chase_10 - no alert if the same stock and side was already tracked silently earlier today and the alert's premium is 10% or more above that first silent entry (the alert would be chasing a move that already happened: 0 of 4 such alerts reached T1 so far) (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 22 alerts, 17 wins, 16 reached T1, +₹59,274; with the rule 22 alerts, 17 wins, 16 reached T1, +₹59,274.
- **Out-of-sample:** live 33 alerts, 27 wins, 25 reached T1, +₹71,052; with the rule 21 alerts, 16 wins, 14 reached T1, +₹35,788.
- Trade-off out-of-sample: drops 11 winner(s), avoids 1 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹35,264 out-of-sample; check the trade-off line before approving. One change per week.

### early_threshold_65 - before 11:00 the alert score is 65 instead of 70 (the silent calls tracked 74 minutes earlier than the alert reached T1 more often); the NIFTY gate still applies; later in the day the score stays 70 (proposed 2026-12-11)
- In-sample (shaped by these days, do not trust): live 22 alerts, 17 wins, 16 reached T1, +₹59,274; with the rule 27 alerts, 19 wins, 18 reached T1, +₹37,404.
- **Out-of-sample:** live 33 alerts, 27 wins, 25 reached T1, +₹71,052; with the rule 36 alerts, 27 wins, 25 reached T1, +₹55,943.
- Trade-off out-of-sample: drops 0 winner(s), avoids 0 loser(s), adds 0 winner(s) and 3 loser(s).
- Verdict: worse by -₹15,109 out-of-sample; check the trade-off line before approving. One change per week.

### momentum_part_min_60 - no alert unless the momentum part of the score is at least 60 (a thin daily trend cannot be carried over the line by volume alone); rows without score parts pass (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 49 alerts, 38 wins, 35 reached T1, +₹108,896.
- Trade-off out-of-sample: drops 5 winner(s), avoids 0 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹14,089 out-of-sample; check the trade-off line before approving. One change per week.

### min_premium_10 - no alert when the option premium is under Rs 10 (tiny premiums have big relative spreads and a stop worth only a few ticks) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 38 alerts, 30 wins, 29 reached T1, +₹74,926.
- Trade-off out-of-sample: drops 13 winner(s), avoids 3 loser(s), adds 0 winner(s) and 0 loser(s).
- Verdict: worse by -₹48,060 out-of-sample; check the trade-off line before approving. One change per week.

### intraday_15m_must_agree - no alert unless the stock's 15-minute EMA9 vs EMA20 agrees with the trade (rows without intraday data pass) (proposed 2026-11-27)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 53 alerts, 42 wins, 39 reached T1, +₹118,770.
- Trade-off out-of-sample: drops 2 winner(s), avoids 0 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: worse by -₹4,215 out-of-sample; check the trade-off line before approving. One change per week.

### window_0950_1430 - alerts only between 09:50 and 14:30 (skip the opening half hour and the last stretch) (proposed 2026-11-26)
- In-sample (shaped by these days, do not trust): live 1 alerts, 1 wins, 1 reached T1, +₹7,340; with the rule 1 alerts, 1 wins, 1 reached T1, +₹7,340.
- **Out-of-sample:** live 54 alerts, 43 wins, 40 reached T1, +₹122,986; with the rule 50 alerts, 39 wins, 36 reached T1, +₹127,047.
- Trade-off out-of-sample: drops 5 winner(s), avoids 0 loser(s), adds 1 winner(s) and 0 loser(s).
- Verdict: better by +₹4,061 out-of-sample; check the trade-off line before approving. One change per week.
