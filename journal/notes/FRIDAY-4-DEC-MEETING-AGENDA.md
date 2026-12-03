# Friday 4 Dec 2026 weekly meeting - MASTER AGENDA
Built 3 Dec from the whole chat history (24 Nov - 3 Dec), FUTURE_PLAN.md and all journal notes. Nothing changes in the live rules until Ajith approves; max ONE rule change per week.

## A. Week review (Ajith, 2 Dec)
1. Week P&L: alerts 26 Nov-3 Dec: 34 alerts, Plan A -26,664 / Plan B -19,696; investment, return, % return (A and B), peak capital vs the Rs 1 lakh account; per-day table; per-call list with profit/loss.
2. Which alerts worked best / worst and why.
3. Which silent calls worked, why the score stayed under 70 (volume-by-time-of-day, flat OI, momentum), how to lift good silent calls to 70+ without lifting bad ones (trade-off).
4. Plan A (full plan) vs Plan B (1 lot at T1) vs 1-lot-one-target; trailing/exit-at-current-price idea.
5. Silent winners from 26 Nov (TCS, HCLTECH...) - the continuation profile; learning loop (are nightly learnings logical, any data discrepancies, trade-offs).

## B. Losses: all directions + route to break-even/profit (Ajith, 2 Dec)
The ten directions in weekly-meeting-loss-directions.md: time left/late entries, alert-after-the-move, stop geometry (stop ~19-24% vs T1 ~14%; T1 reached ~29%), market direction, theta/strike choice, liquidity/fills, exit plan, score parts, position size/loss cap, no-trade conditions. Each with data, recommendation, and a labelled action.

## C. Ajith's ideas to decide
1. Daily PROFIT LOCK (Plan B Rs 5,000 / Plan A Rs 10,000, booked + open, exit all at current price, message, then only score 85+; scale later; target ~Rs 1 lakh/month) + BAD-DAY LOSS LIMIT (suggested B -4,000 / A -8,000, counting open losses). Implement only after approval. Reality check: Plan B has not reached 5,000 on any of 6 days.
2. CE vs PE by market direction (3 Dec): CE lost on bearish days; test a NIFTY-direction gate/penalty (0.3/0.5/0.75%), stop CE after 2 CE stops on a bearish day. Review the live 'against the day's move' gate (27 Nov, 0.5%): blocked vs allowed trades.
3. SUPPORT / RESISTANCE (26 Nov, 27 Nov): today levels are logged only (20-day high/low, previous-day high/low, pivots, round numbers, room % to next level) and shown as 'broke above resistance' text; NOT scored. Decide: room-to-run gate (lab candidate room_to_level_1pct), intraday levels for indexes, breakout-above-resistance trigger (INFY 27 Nov: sat under previous-day high/1200, broke out 14:18), use levels to choose premium/strike/targets. Run the lab test before the meeting.
4. Alert-after-the-move pattern (BEL, INFY, LICHSGFIN, BPCL, MAXHEALTH, UJJIVANSFB): time-adjusted volume, chased gate, heads-up promotion.
5. Strike choice (Ajith 25-26 Nov): ATM first, reasoned cheaper strikes, 'not tested yet' note, rank by reward per rupee; cheaper strikes also for indexes; review the 'Strike type' table; verify the 3 Dec sent-vs-skipped list (KARURVYSYA, BLUESTARCO, FORCEMOT appeared in both).
6. Repeat-alert rules: stocks one per day; indexes max 3, closed + 30 min, different strike after profit; alert counts per day; more than 75/80 score exceptions.
7. Score thresholds: alert 70, heads-up 65-69.9; bands 70-72 vs 73+; score for index heads-up band.
8. Late alerts: cutoff 14:45; late entries cannot reach T1; time-scaled targets or time-based exit.

## D. Rule-lab / data candidates and bugs
Candidates (out-of-sample only): rsi_cap_65, stretched_penalty_10, continuation_bonus_10, oi_must_agree, move_1pct_with_trade, window_0950_1430, day_move_not_against, volume_credit_only_if_move_agrees, daily_price_vs_ema9, daily_ema_gap_1pct, min_premium_10, nifty_with_trade (+19,828 vs live, 12 alerts - too early), momentum_part_min_60, continuation_late_day, room_to_level_1pct, intraday_15m_must_agree, VOLUME_TIME_ADJUST.
Fix: lab baseline ignores repeat index alerts (replay 5 alerts +922 vs real 7 alerts +11,018) - fix before trusting comparisons.
Index regime silent test (not working: 12 trades, 4 wins, ~-21k over 4 days; keep/drop). Index heads-up band. Index OI flat early in the day. 15-minute AGAINST and stretched flags did not predict losses. Opening-half-hour entries. Liquidity gate (APLAPOLLO PE ~9 lots) + real bid/ask paper fills + brokerage/taxes (FUTURE_PLAN 4.3, review item 10).

## E. Bot health / plumbing
First scan 3.1 min (fixed), avg 58 s, 500 rate-limit retries, 15-min data 14 failures, workflow guard, cron-job.org timers (09:15, 09:25; optional Fri 17:00 weekly review, 20:00 holiday notice), daily Telegram delivery, check login after secret change.

## F. Coverage / roadmap (FUTURE_PLAN.md)
Universe cap (done, 221 symbols); advisor-call ledger (Ajith to send ALL advisor calls, winners AND losers, with times; so far NIFTY 25850 PE, VEDL, GVT&D, INFY 1200 CE); money-in-use cap (peak capital A 281,778 vs Rs 1 lakh account); MIDCPNIFTY; SENSEX (BSE, asked 25 Nov); commodities/MCX (asked 25 Nov, decide after 2-3 weeks); better intraday signals; live streaming; real orders (far future, SEBI algo rules). Checkpoints 11 Dec (2 weeks) and 18 Dec (3 weeks). Decide whether the 2-3 week freeze still stands, given the 27 Nov gate and the 1 Dec/2 Dec coverage fixes.
