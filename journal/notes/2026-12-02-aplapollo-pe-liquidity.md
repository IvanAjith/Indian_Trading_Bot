# 2 Dec 2026 - APLAPOLLO 1580 PE alert (10:14, Rs 42.00): thin option contract

Alert: score 70, 1580 PE (1 strike OTM, cheaper strike because ATM Rs 20,300 was over budget), lot 350, option volume 3,150 (about 9 lots for the whole morning), OI 122,500, 15-minute trend AGAINST (EMA9 above EMA20, price below VWAP), stock volume 2.5x its 20-day average.
Outcome so far (user's chart, 11:22): T1 48.30 and T2 54.60 both reached; last print 60.00. The option chart is a sparse step (one big candle 42 -> 60 and flat lines), previous close shown 122.20 - i.e. very few trades, prices jump rather than trend.
Observations:
1. Liquidity: the only option liquidity gate is STRIKE_MIN_VOLUME = 200 units (under one lot of 350) and STRIKE_MIN_OI = 1000. This contract passed with 3,150 units. A 2-lot position (700 units) is ~22% of the morning's volume; real fills at the planned entry/T1/T2 prices are not guaranteed, and the paper P&L assumes the last traded price. No bid/ask spread check exists.
2. The 15-minute AGAINST flag was again wrong (it also flagged the 30 Nov NIFTY 25800 call, which hit T1). 2 samples, both wrong so far; still only logged, not used.
3. An early alert (10:14) happened because real volume came in (stock volume 2.5x average) - consistent with the volume-timing pattern: early alerts need heavy volume.
Candidate for the weekly meeting (not applied): a stricter option liquidity gate (volume of at least a few lots, and/or a bid/ask spread limit) and paper P&L at bid/ask instead of last price.
