# Daily report - Fri 1 Jan 2027 (package day 5; first day of the 50-lot floor and the NIFTY tape; market WAS open)

**1. Result:** 0 alerts, Rs 0. Week to date (28 Dec-1 Jan): A +48,568 (+12.7%), B +21,803 (+11.4%), 9 of 13 reached T1 (69%). MTD / YTD (2027) start at Rs 0. All history since 26 Nov: A -78,267 (-1.4%), B -45,651 (-1.7%), 39% (71/184).
NIFTY: opened -0.5% (gap down), recovered to about -0.05%; every index reading neutral (NIFTY 44 neutral, first bearish/bullish none; BANKNIFTY bearish 14:05 only).

**2. Silent winners / 3. losers (stock paper trades, 25):** 4 reached T1 (DELHIVERY PE +8,985 A, PREMIERENE PE +4,888, WAAREEENER PE +1,989, SBILIFE PE +1,395); silent Plan A -18,370, Plan B -8,458. Losers: MARUTI -6,793, ADANIENT -7,503, HDFCLIFE -7,128, APLAPOLLO -5,089. A flat day: stock puts scored 60-69, none reached an alert.
**4. Alert timing:** none. **5. Gated signals:** 13 blocks: 5 volume floor (ADANIENT 66, SBILIFE 68.7), 4 dead zone (DELHIVERY 65.7, ASTRAL 70.1), 2 against the day's move, 2 put rule (NIFTY not <= -0.5%). Would-have-alerted list: ADANIENT (-7,503), SBILIFE (+1,395), DELHIVERY (+8,985: dead zone blocked a winner at NIFTY -0.17%), ASTRAL (-204). Net of the four about +2,700 A. One more: EICHERMOT CE score 82, volume 2.5x at 13:50 (after the 13:30 cutoff): silent, -748 A. The package and the rules before it both sent 0 alerts today.
**6. Bot health:** 292 scans, 209 symbols, first scan 6.9 min (slow start), average 55 s (slowest 326 s), API calls 9,337, retries 304 (fewer than 30 Dec's 664), 15-minute data 162 ok / 44 failed (21%: higher than 30 Dec 9.0% and 31 Dec 9.6%; watch), 961 rows clean.
**New data check - NIFTY tape:** file arrived: 292 rows, 09:27-15:12, all with option legs, PCR, OI walls, breadth. Gaps: IV comes back as 0 for every option quote (the broker feed gives no IV - I will compute it from the price when needed); heavyweights: only 9 of the 12 named index stocks are in the scanned list; the first row had 101 stocks (partial first scan), later rows 213.
**NIFTY candidates:** NIFTY silent triggers today: vwap_flip CE 10:17 reached T1 (+943 A), range_break CE 10:39 lost (-5,290), prev_level_break CE 12:34 lost (-5,286), range_break PE 13:48 reached T1 (+855). Scoreboard after today (model, first signal per day): vwap_flip all-day skipping Mon/Tue 11 calls 73% T1 (+7,996); range_break 11:30-13:30 skipping Mon/Tue still 11 calls 64% (+5,741; it did not fire today). Unchanged verdict: leads only.
**Package check (session 5 of 10):** unchanged (no alerts): live 13 calls B +21,803 (after charges +20,803) against old-rules replay +30,002 (+28,596); criteria as before (user's test - a positive Plan B week after charges - still met).
**What the package saved (today):** 0 / 0 (no alerts under either); against no gates (2 alerts, -952 A / -476 B) it saved +952 A / +476 B. Year to date table: package +129,031 A / +68,114 B against old rules +72,287 / +36,010 and no gates -45,273 / -31,232.
**7. Recommendations:** none. **8. Agenda:** 15-minute data failures (21% today); flat-day behaviour (two flat days, 1 alert in total: the package is quiet when NIFTY is quiet); one blocked winner (DELHIVERY) is the dead-zone cost on a flat day. **9. Patterns:** replicated - flat NIFTY days give silent puts about 16% T1 (4 of 25) and few alerts; the dead zone blocked 1 winner, 3 losers.


## Gate report (added 1 Jan after the user's request)
**Gates: what each blocked signal would have done (replay of its silent paper trade, before charges)**
- ADANIENT PE 09:46 (score 66): blocked by volume band (NIFTY -0.50%) - did not reach T1, it would have lost ₹7,503 Plan A / ₹3,751 Plan B
- SBILIFE PE 10:15 (score 69): blocked by volume band (NIFTY -0.29%) - reached T1, it would have made ₹1,395 Plan A / ₹1,512 Plan B
- DELHIVERY PE 10:55 (score 66): blocked by NIFTY dead zone (0.2%) (NIFTY -0.17%) - reached T1, it would have made ₹8,985 Plan A / ₹2,802 Plan B
- ASTRAL PE 11:50 (score 70): blocked by NIFTY dead zone (0.2%) (NIFTY -0.07%) - did not reach T1, it would have lost ₹204 Plan A / ₹102 Plan B
**Gate totals today**
- volume band: blocked 2, 1 would have reached T1, Plan A -₹6,108 / Plan B -₹2,239 = IN YOUR FAVOUR - saved ₹2,239 of losses
- NIFTY dead zone (0.2%): blocked 2, 1 would have reached T1, Plan A +₹8,781 / Plan B +₹2,700 = AGAINST YOU - cost ₹2,700 of profit
- Blocked the most: volume band (2). All gates together: Plan A +₹2,673 / Plan B +₹461 = AGAINST YOU - cost ₹461 of profit
**Gate totals since the package (28 Dec)**
- NIFTY dead zone (0.2%): blocked 12, 5 would have reached T1, Plan A -₹7,216 / Plan B -₹7,148 = IN YOUR FAVOUR - saved ₹7,148 of losses
- volume band: blocked 8, 5 would have reached T1, Plan A +₹16,395 / Plan B +₹7,577 = AGAINST YOU - cost ₹7,577 of profit
- stock put needs NIFTY <= -0.5%: blocked 3, 3 would have reached T1, Plan A +₹18,762 / Plan B +₹7,117 = AGAINST YOU - cost ₹7,117 of profit
- premium under Rs 5: blocked 1, 0 would have reached T1, Plan A +₹2,064 / Plan B +₹1,032 = AGAINST YOU - cost ₹1,032 of profit
- Blocked the most: NIFTY dead zone (0.2%) (12). All gates together: Plan A +₹30,005 / Plan B +₹8,578 = AGAINST YOU - cost ₹8,578 of profit

**IV (computed from the tape, Black-Scholes):** ATM IV 11.7% at the open, 10.2-10.4% at 13:00-14:00, 9.7% at 15:00 (median 10.8%) on a flat day: about 2 volatility points (roughly 15% of an ATM premium) lost on top of time decay. Call and put IV differ by under 1 point all day. Code: nifty_lab/iv.py.
