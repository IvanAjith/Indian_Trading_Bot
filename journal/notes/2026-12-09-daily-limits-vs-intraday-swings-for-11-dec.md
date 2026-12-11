# Daily limits vs intraday swings - for the 11 Dec meeting (written 9 Dec)
Question (user): on 9 Dec the day hit the loss limit first, later reached about +Rs 7,000, then fell back. Would a wider loss limit plus a profit lock do better?

Data: 7 trading days with price paths (30 Nov - 9 Dec), gated replay alerts, mark-to-market curves. Plan A mid-trade values are approximate. In-sample, 7 days.
- 9 Dec Plan B: low -5,819 at 10:29, high +5,762 at 12:26, final -5,367. Plan A: loss limit crossed first, then +10.9k at 10:41, final -13.6k.
- Plan B, lock +5,000 with loss limit counted on open marks: loss 3,000 -> +8.9k; 5,000 -> +13.2k; 7,500 or wider -> +24.2k. Almost all of the difference is 9 Dec (one day).
- Counting the loss limit only on CLOSED trades gives +24.2k for Plan B at any limit 3,000-7,500, worst day -5,689; Plan A +51.4k, worst day +5,008. The early dip was open trades that later reached T1 (KPITTECH, ETERNAL, TATAELXSI).
- Days that dipped below -4,000: 4 Dec and 9 Dec recovered to +5,000; 3 Dec did not. 3 of 7 days.
- Giveback rules (exit after giving back 40-50% of the peak): +15.5k to +18.9k, lower than a fixed lock.
Trade-offs: a wider or realized-only loss limit lets open losers run, so one bad day can be bigger (worst case = closed losses + open trades at their stops, about Rs 8,000 on Plan B). Fixed lock banks profit but stops a day that could run. Decision for 11 Dec.

## Built 9 Dec (message only; awaiting merge) - decide keep/revert/tune on 11 Dec
- Limit notes: one PROFIT and one LOSS note per plan per day (fix: a plan that sent a profit note could not send a loss note).
- Loss limit now counts CLOSED trades only (`DAY_LIMIT_LOSS_ON_CLOSED = True` in config.py). Profit lock still counts closed + open marks. Values unchanged: Plan A +5,000 / -8,000 on Rs 1 lakh; Plan B +5,000 / -5,000 on Rs 50,000.
- Loss note shows the closed-trade loss. Worst case on Plan B is closed losses plus open trades hitting their stops (about Rs 8,000).
- Lab: replay now skips over-budget signals; 9 Dec `lift_nifty_gate` is -16,242 vs live -13,587 (gate helped by 2,655).
- Evidence to collect from 10 Dec: for each day, did the loss note fire, was it later than the old open-marks rule would have fired, and what did the day end at. Review the curves (helper: limit_sim_helper_2026-12-09.py in this folder).
- Questions for Friday: keep closed-only loss counting? change lock/loss values? giveback rule (tested lower than fixed lock)? caution message (-8%) interplay: early dips are where cautions fire and where winners dip first.

## 10 Dec 2026 - caution message now reads the underlying (user request after the SAIL 152.5 PE caution)
The first live caution (SAIL PE, premium -8.1%) only quoted past odds. Request: look at what the stock itself is doing.
Built (message text only, branch claude/dazzling-lovelace-5cvomn, `caution_diag.py`): stock at entry vs now and whether that is with/against the trade; cause (stock reversal vs premium decay/IV when the stock is flat); rejection at today's / yesterday's high or low after a move in our favour; expected-vs-now checks (15-min EMA trend, price vs VWAP, stock vs entry level, NIFTY direction) with a short reading. Falls back to the old message if the live read fails.
Friday: check on real cautions whether the reading ("stock confirming" vs "premium bleed") separates trades that hit the stop from those that recovered to T1. Not yet logged per trade - offer to add `caution_reading` to the journal row.

## 10 Dec 2026 - first real caution result
SAIL 29 DEC 152.5 PE: caution at premium Rs 3.51 (-8.1% from entry Rs 3.82); the trade then hit its stoploss (Rs 3.10). Reported by the user during the day. Caution time and the exit time/price to be filled in from the end-of-day summary and journal row. Counts as one "caution then stop" case for the Friday keep/tighten/drop review (the caution was before the old plain-text version; the underlying-read version started 11 Dec run).

## 10 Dec 2026 - caution reading is now logged (needs merge)
Each trade row gets `caution_reading`: reading (confirming / mixed / bleed), stock move since entry, move in the trade's favour, checks failed of total, which checks flipped, whether the move was rejected at a day/previous-day level, option drop %. The weekly review and nightly note show cautions split by reading (stops, T1, exit-at-caution result). Question for Friday: does "stock confirming the loss" really precede stops more than "premium bleed"?

## 10 Dec 2026 - missed NIFTY 15 Dec 26000 PE (user chart, 14:22)
Premium ran from about Rs 190 (low ~12:15) to Rs 311.75 (+65.9% on the day) with a change of character about 13:00-13:15. No alert and, because silent index-regime trades are off since 4 Dec, no silent trade.
Likely reasons (to verify from tonight's regime log, trades and score rows): (1) the main screener sets bias from DAILY RSI + EMA9/EMA20; NIFTY made new highs 7-9 Dec so the bias is bullish and NIFTY only produces calls until the daily EMAs flip; (2) the only intraday bearish detector is the silent index-regime test (15-min EMA9<EMA20 + below VWAP + day <= -0.3%); it logs readings but REGIME_OPEN_TRADES=False; (3) a gap-up day that reverses late may not satisfy the day-change condition for long.
History: regime BEARISH readings were frequent on 1-3 Dec (23/39/29 readings); the 12 silent regime trades went 4 wins, -Rs 21k, because they entered after the drop. Trade-off for Friday: re-enable silent regime trades (data only), or a stricter index trigger (break of previous-day low + change of character), vs the 13:00 alert cutoff which would also block late winners like this one.

## 10 Dec 2026 - can the bot capture NIFTY puts/calls intraday? (user priority)
Question: stock puts alerted today but NIFTY itself produced no put. NIFTY is the cheapest lot and the main index, so it matters.
Cause: stocks get bias from their own daily trend (several were bearish); NIFTY's daily trend is bullish (new highs 7-9 Dec), so it only scores calls. Intraday direction is seen only by the silent regime test (trades off since 4 Dec).
Check of the existing intraday regime signal on the regime log (1-9 Dec, spot path, crude option proxy: T1 needs ~0.23% spot move in favour before ~0.28% against; excludes decay and fills):
- NIFTY first signal per day: bearish 1 T1 / 4 stops (5 days), bullish 1 T1 / 4 stops (5 days). With a previous-day-level break added: bearish 1 T1 / 2 stops, bullish 1 T1 / 0 stops / 1 open (tiny n).
- BANKNIFTY and FINNIFTY about 2 T1 / 2 stops each way.
So the current regime trigger is NOT a reliable capture: it fires late or whipsaws. A better trigger is needed (candidates: change of character / swing break on 15-min, VWAP reclaim/loss with EMA flip, previous-day level break plus time filter). To design against today's move once the 10 Dec regime log is saved. Data-only multi-trigger silent tracker proposed; alert decision at the next meeting (live change slot already used by the NIFTY gate).

## 10 Dec 2026 - silent index trigger tracker built (needs merge; tuned tonight on 10 Dec data)
index_triggers.py: three silent triggers for NIFTY/BANKNIFTY/FINNIFTY - prev_level_break (price through yesterday's low/high after 10:00), vwap_flip (opposite side of VWAP within the last hour, now two readings on the new side, 15-min EMA agrees), range_break (close beyond the previous 60-minute high/low by 0.05%, right side of VWAP). One silent paper trade per index/trigger/side per day, variant 'index_trigger', kept out of every other table; own table "Index intraday triggers" in the nightly note and weekly review.
Replay on the regime log 1-9 Dec (crude proxy: T1 = 0.23% spot in favour before 0.28% against; all 3 indexes; untuned, small n): prev_level_break bear 5 T1 / 4 stops (10), bull 4 / 3 (8); vwap_flip bear 4 / 5 (11), bull 10 / 3 (13); range_break bear 9 / 10 (22), bull 7 / 10 (21). Better than the old first-regime-state trigger (NIFTY 2 of 10 reach T1), but still a hint. Helper: index_trigger_backtest_helper_2026-12-10.py.
Friday: does any trigger earn index alerts? Compare calls vs puts per trigger, entry times, and the cost per lot.

## 10 Dec 2026 - index triggers checked on the real NIFTY move (no tuning needed)
Regime log: NIFTY 25,948 (09:28) -> 25,737 (15:11), -0.87%; BEARISH 46 of 55 readings, below yesterday's low from about 13:18. Triggers (written before seeing 10 Dec): vwap_flip bearish 10:18, range_break bearish 10:29, prev_level_break bearish 12:50 - all three NIFTY, all with 0.37-0.6% favourable spot move by the close (about +35-40% on an ATM put at delta ~0.5-0.6, estimate; option path not logged). BANKNIFTY: vwap_flip bear stop, range_break bear T1, range_break bull stop, vwap_flip bull T1, prev_level_break open. FINNIFTY: three bearish T1, one bullish stop. Out-of-sample for 10 Dec; still small n. Tracker (branch) ready to merge.

## 11 Dec 2026 - profit-giveback note (user request after VMM 82 PE: almost +Rs 1,500, then stopped for -Rs 4,753 Plan A)
Built (message only, branch, needs merge; applies from the next session): a trade that was at least 8% in profit before T1 and has fallen back to within 1% of cost gets ONE note: peak, now, exit-at-cost vs now vs stop, the live stock reading (same as the caution, giveback wording), and past odds. Plan and stop unchanged. Fields logged on every trade: giveback_at, giveback_price, giveback_peak, giveback_reading; weekly review/nightly note have a "Profit-giveback monitor".
Replay of 210 trades with price paths (30 Nov-10 Dec, mostly silent; alerted only 46; 1% slippage; in-sample): peak >= 8% then back to cost+1%: 22 trades, 6 later reached T1, 8 hit the stop, 8 other; exiting at that point: Plan B +Rs 12,646. Alerted-only: 3 trades, -Rs 777 (too few). Other settings: peak 6% / cost: +10.0k (41 trades); peak 10%: +7.7k (14); exit at cost-3%: +17.8k but a deeper exit.
Trade-off: exits some trades that would still reach T1 (27%) vs saves the full stop (36%). Friday: keep / change the 8% and +1% settings / combine with the -8% caution.

## 11 Dec 2026 - giveback replay: sell half vs sell all vs wait (Plan A) and exit at cost (Plan B)
Replay of 210 trades with price paths (30 Nov-10 Dec, mostly silent, in-sample, 1% slippage). The engine re-runs the bot's rules on the premium path: stop about 18.8% below entry, T1 +15% (stop to cost), T2, T3, square-off 15:10, lots per target as the bot. Validation vs the journal: 167 of 210 trades within 5%/Rs 300; sum -94.8k vs actual -112.0k (the path is sampled once a minute, so the replay is a little kinder at the stop); differences between variants are like-for-like. Helper: giveback_sell_half_replay_helper_2026-12-11.py.
Trigger: peak >= 8% before T1, then back to cost +1%. Fires on 22 trades (6 later reached T1, 8 hit the stop, 8 other).
Plan A total over all 210 trades: wait -94,799; sell ONE lot at cost, rest unchanged +10,856; sell ALL lots at cost +22,362; sell one lot and tighten the rest's stop to 3% below cost +25,783 (best).
Why: the 8 stop-outs cost -53.0k if you wait (-29.4k with half sold, -4.6k selling all); the 6 later winners paid +30.7k if you wait (+14.6k half, -2.0k all). Stops outweigh winners in this sample.
Plan B on the 22 fired trades: wait -18,750 vs exit at cost -6,104 (+12,646).
Alerted trades only (3 fired: INFY 8 Dec, TCS 9 Dec, JSWENERGY 10 Dec): half -902, all +215, half+tight stop -1,833 - no signal (n=3). 8 Dec -1.9k, 9 Dec +2.1k, 10 Dec -1.1k for half.
Other settings (peak 6% / 10%, cost +0%): same sign, sizes +7k to +13k for half, +9k to +23k for all.
Recommendation for Friday: keep it as a message; suggested action = Plan A sell one lot at cost and tighten the rest to cost -3%; Plan B exit at cost. Judge it on 2+ weeks of real alerted trades; do not make it automatic. Giveback note text updated accordingly (branch).
