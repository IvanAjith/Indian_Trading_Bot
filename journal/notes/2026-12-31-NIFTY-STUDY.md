# NIFTY index study (31 Dec 2026) - how to get optimized NIFTY calls without touching the package

Data: 23 sessions (30 Nov - 31 Dec) of NIFTY readings every ~5 min (spot, VWAP, 15-min EMA trend, day high/low, previous-day high/low), 55 real silent NIFTY option paper trades (prices every ~1-2 min), 53 with the spot path. Code: journal/notes/nifty_lab/ (run in that order: calib, validate, study1-3, grid, null, analyze). All numbers Plan B (1 lot of 65, T1 +15%, stop -18%, cutoff 15:10), after 1% slippage each way and Rs 65 charges. Nothing here changes the live bot.

## 1. How the option behaves (calibrated on the real paths)
- 1 NIFTY point of spot = about 0.5 point of premium (delta 0.50-0.57; 0.35-0.40 on expiry day).
- Premium lost per hour just from time (share of the entry premium): 6 days to expiry ~1.5%/h, 4-5 days ~2-5%/h, 1 day ~12%/h, expiry day 20%+/h (noisy). NIFTY expires on Tuesdays (Mon = 1 day, Tue = 0).
- T1 (+15%) needs roughly +0.2% in NIFTY; the stop (-18%) is about -0.25% against. In the real silent trades T1 came after a median 11 minutes and every stop after a median 16 minutes - these are fast, either-way trades.
- Break-even bar: with costs, T1 has to be reached about 62% of the time. Silent NIFTY trades: 45% (55 trades, Plan B -Rs 19,269). The stock package: 73%.
- Model check: the simulator reproduces the real outcome (T1 yes/no) for 89% of the 53 real trades, correlation 0.80 on per-trade return, and is a little pessimistic (-5.3% vs -2.0% average per trade).

## 2. What NIFTY did on the 23 days (technicals vs next 15/30/60 minutes)
- Down-trend days (day change <= -0.8%): 2 Dec, 10 Dec, 16 Dec, 24 Dec, 29 Dec, 30 Dec, 1 Dec; up days (>= +0.6%): 30 Nov, 11 Dec, 31 Dec; the rest flat or reversing (8 Dec +0.70% then -0.66%).
- Over every reading the average move in the next 30 minutes is -0.006%: no drift. A 30-minute move of 0.2% or more happens only 22% of the time.
- Moves cluster at 09:45-10:45 (30% of readings) and 11:30-12:30 (29%); 10:30-11:30 is quiet (12%) and after 13:30 only 14%. Entries after 13:30: 5 trades, 0 reached T1.
- No continuation or reversal edge: after a 30-minute thrust of 0.25% or more the next 30 minutes average 0.00% (up) and -0.01% (down); opening-range breakouts, price above/below VWAP with EMA agreeing, near the day high/low, below/above yesterday's low/high: all within +/-0.03% of zero. Two weak tilts only, both single-period hypotheses: price below VWAP while the 15-min EMA is still up -> fell 40% of the time vs rose 14% (153 readings, 15 days); after +0.3% to +0.6% days -> fell 41% vs rose 13% (79 readings, 9 days). The month's drift was down, so downside tilts look better than they are.
- Stock breadth (net number of stock CE vs PE signals in the last 30 minutes) predicts nothing for NIFTY (net PE >= 5: -0.053%, 82 readings).

## 3. Search (the way the package was built)
88,345 combinations: 8 signals (prev_level_break, vwap_flip, range_break, opening-range break, 15/30-min thrust, regime, fade from VWAP) x entry window x agree-with-day / counter x minimum day change x VWAP/EMA agreement x expiry choice (nearest / next week if <= 1 day / skip those days) x exits (base, T1 10/20%, stall, break-even) x 1-2 trades a day x stop-after-loss. Walk-forward: first half (30 Nov-11 Dec) vs second half (14-31 Dec).
- Median combination loses Rs 6,308 (15% positive); 6.3% positive in both halves.
- Best combinations (11:30-13:30, VWAP+EMA agree, next-week expiry on Mon/Tue, T1 20%, 2 trades, stop after a loss): n = 36, T1 47%, Plan B +Rs 23,967, +12,531 / +11,437 by half, 6 of 6 weeks.
- Reality check (random buy-or-sell direction on the same grid, 3 seeds): the best random combinations reach +Rs 21,500 to +26,200 total and +9,300 to +11,900 in the worse half. The best real combination is inside that range, so it cannot be told apart from luck.
- What does separate real from random (average per trade, real vs random): vwap_flip -70 vs -571; skip expiry/Monday days -126 vs -337 (nearest expiry -362); starting 11:30 -96 vs -205 (starting 09:45 -406); stop after first loss -235 vs -401. These are risk-structure effects, small and all still below break-even.
- Exits (3 triggers, model, per trade): all day / all expiry days -106 to -522 for every stop/target pair; 11:30-13:30 on Wed-Fri: -75 to +143 (best stop 18% / T1 20%: +143, n = 28, T1 43%).

## 4. Real silent trades, by group (real prices)
| Group | Trades | T1 | Plan B |
|---|---|---|---|
| all | 55 | 45% | -19,269 |
| expiry day / 1 day | 22 | 36% | -7,801 |
| 4+ days to expiry | 33 | 52% | -11,468 |
| entry 11:30-12:30 | 9 | 44% | +238 |
| entry after 13:30 | 5 | 0% | -8,130 |
| range_break | 18 | 61% | +3,093 |
| vwap_flip / prev_level_break | 11 / 11 | 45% / 45% | -3,275 / -2,811 |
| regime change (bull/bear state) | 15 | 27% | -16,276 |
| 4+ days to expiry and entry 11:30-13:30 | 7 | 71% (5) | +2,506 |

## 5. Conclusion and shadow candidate
- No technical gives NIFTY a predictable 15-60 minute direction in this sample; an option bought on one needs a 62% hit rate and the signals deliver about 45%. Do not alert NIFTY from these.
- Best structured candidate to keep watching (logging only, nothing live): the three silent triggers (prev_level_break, vwap_flip, range_break), only 11:30-13:30, only on Wed/Thu/Fri (4+ days to expiry), max 2 a day, stop for the day after a loss, T1 20% / stop 18%. Model: about break-even to +Rs 140 a trade (28 trades); real similar trades: 7, 5 reached T1, +Rs 2,506.
- Revisit at the end of January with at least 40 candidate trades: T1 >= 60% and Plan B after charges positive in both halves. Ideas that need data we do not have yet: 1-minute NIFTY spot, option IV, India VIX level, gap-open size, event days.
- The stock package is untouched.
