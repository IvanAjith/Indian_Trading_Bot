# 3 Dec 2026 – daily report (8 parts)

## 1. Result
13 alerts, 4 wins, 2 reached T1. Plan A -26,284 (-5.7% on 462,534 invested); Plan B -15,722 (-6.8%). Peak capital A 281,778 / B 140,889.
Winners: CROMPTON PE +7,116 (T1+T2), CIPLA CE +6,553 (T1+T2, 14:12 alert), BLUESTARCO +2,288, UJJIVANSFB +320.
Losers: 4 stops (VOLTAS -7,575, MAXHEALTH -7,518, ICICIGI -8,216, KARURVYSYA -8,711 = -32,020) + square-offs TECHM -6,000, SRF -1,648, CONCOR -1,425, FORCEMOT -1,410, MAZDOCK -59.
By side (alerts): CE 8 trades 2 wins -17,584 | PE 5 trades 2 wins -8,700. Silent: CE 12 -24,158 | PE 9 +4,670.
Week-to-date alerts (26 Nov-3 Dec): 34 alerts, A -26,664, B -19,696 on invested A 1,249,203 / B 604,688.

## 2. Silent calls that reached T1 (7, all wins, A +30,232)
CROMPTON PE 09:44 (60.2, T1 09:49, +7,030) – alert came 09:48 at 78.5, 4 min later: timing fine.
CIPLA CE 11:31 (60.3, T1 14:12, +6,413) – alert 14:12, trade hit all targets: fine.
NIFTY PE regime test 11:38 (trail +5,980, peak +42.8%).
UJJIVANSFB PE 10:30 (64.0, T1 12:12, +4,800) – alert 12:44 AFTER the move: +320 only.
BEL CE 09:35 (62.5, T1 10:01, +2,009, cost stop), MAXHEALTH CE 09:41 (67.4, T1 11:02, +2,221) – alert 11:07 AFTER the move -> stop -7,518.
SUZLON PE 10:59 (60.6, T1 12:08, +1,778).
Why silent: score 60-67 each time; every one carries low_volume (volume part ~0 before 13:00) + near_threshold. Same time-of-day volume pattern.

## 3. Losers
4 stops: VOLTAS/MAXHEALTH/ICICIGI CE were stock spikes (+3.4%, +4.3%, +1.9%) on a day NIFTY was -0.15..-0.28% (CE against market); KARURVYSYA PE entered after spot already -5.8% (chased). All 4 hit the full ~4,000/lot cap. Chased alerts today 2 wins/7 (-17,851) vs not chased 2/6 (-8,433).
Square-offs 6 alerts mostly 13:00+ entries with little move.

## 4. Alert timing
Alert after the silent winner's move: MAXHEALTH (silent T1 11:02, alert 11:07, lost), UJJIVANSFB (T1 12:12, alert 12:44, ~flat). Timely: CROMPTON, CIPLA.

## 5. Missed / advisor calls
No external call reported today. 10 symbols skipped over budget (>20,000 per lot); KARURVYSYA, BLUESTARCO, FORCEMOT appear both in sent and skipped lists – check whether a cheaper strike was used (verify Friday).

## 6. Bot health
280 scans, 202 symbols, first scan 3.1 min (fix worked), avg 58 s, slowest 180 s, 8,399 API calls, 500 rate-limit retries (watch), 15-min data 199 ok/14 failed, data checks clean 123/123.

## 7. Recommendations
No bug found. Rule ideas (lab/Friday): (a) market-direction gate: CE stock trades with NIFTY <= -0.2% from prev close: 27 trades, 9 wins, Plan A -39,170 (<=-0.3%: 19 trades, -14,481); (b) chased gate; (c) time-adjusted volume; (d) profit lock would NOT have triggered today (Plan B alerts never near +5,000; Plan A max ~+7k vs 10k); a loss limit of -8,000 (A) would have cut the day around 11:34-11:40 (3 CE stops = -23k open+booked by then... check exact time in replay).
Regime silent test today: 3 trades, 1 win (-7,922): 10:42 -7,357, 11:38 +5,980, 13:07 -6,544.
NIFTY 25750 CE 09:29 reached heads-up band (67) - indexes can land in band.

## 8. Agenda for Friday
Market-direction gate, chased gate, time-adjusted volume, late alerts, profit lock + loss limit, plan geometry (stop ~19-24% vs T1 ~14%), liquidity/bid-ask, nightly best candidate nifty_with_trade (+19,828 out of sample, 12 alerts: too early), 3 Dec skipped-vs-sent list check.
