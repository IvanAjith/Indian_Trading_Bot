# 3 Dec – CE vs PE on a bearish day (idea from Ajith, for Friday review)

## Ajith's observation
On a bearish market day the CE calls do badly and the PE calls make the money. Question: should market direction
(side vs. market sentiment) be a factor in the call-quality score?

## Today's snapshot (paper summary pasted by Ajith, mid/late session, 3 open)
CE (3 trades, all stopped): VOLTAS 1220 CE -7,575 | MAXHEALTH 1100 CE -7,518 | ICICIGI 1720 CE -8,216  => -23,309, 0/3
PE (4 trades): CROMPTON 202.5 PE T1+T2 +7,116.5 (closed) | TECHM 870 PE +96 open | CONCOR 405 PE +475 open | UJJIVANSFB 55 PE +1,120 open
Net -14,501.5 (Plan A, -5.8%) | Plan B -8,590 (-6.9%). Only 1 of 7 reached T1. Peak capital A 149,219 / B 74,610.
All three CE stops were the full ~4,000/lot loss cap x 2 lots (~7.5-8.2k each).

## Check against the journal (paper trades 26 Nov - 2 Dec, alerted + silent, de-duplicated; Plan A / Plan B P&L)
| Side | Trades | Wins | Reached T1 | Plan A | Plan B |
|------|--------|------|-----------|--------|--------|
| CE   | 58 | 25 | 15 | -68,731 | -38,926 |
| PE   | 21 | 10 | 8  | +24,502 | +16,652 |
| CE alerted | 18 | 8 | 5 | -7,309 | -7,439 |
| PE alerted | 2 | 1 | 1 | +11,452 | +5,726 |
| CE silent | 40 | 17 | 10 | -61,422 | -31,488 |
| PE silent | 19 | 9 | 7 | +13,050 | +10,926 |

Per day (CE A / PE A): 26 Nov +3,157 / -4,530 | 27 Nov -81,718 / +3,550 | 30 Nov -2,407 / -720 | 1 Dec +11,631 / -4,662 | 2 Dec +606 / +30,865
(3 Dec snapshot: CE -23,309 / PE +8,807 booked+open)

## Reading (to confirm Friday)
- The pattern is real but it is a DAY-DIRECTION effect, not "CE is bad": 27 Nov (CE -81.7k, a down day) and 2 Dec/3 Dec
  (PE wins) are bearish days; 1 Dec (CE +11.6k, PE -4.7k) was a bullish day. Side matching the day's trend wins.
- Excluding 27 Nov, CE is about +13k (Plan A) over the other four days - so CE is not broken, it just loses when the market falls.
- CE calls were still being generated on bearish days: the score judges each stock on its own momentum/OI/volume and the
  market filter only appears as the "against_market" flag (earlier stats: against_market alerts 1 win / 5, -9,910).
- Sample is small (5 days, ~79 trades, and 27 Nov dominates the CE total) - do not change rules on this alone.

## Candidate rule ideas for the lab (test only out-of-sample, ONE change per week)
1. Market-direction gate: when NIFTY is down more than X% from the open/previous close (and index trend bearish), block or
   penalise CE signals (and the reverse for PE on bullish days). Test thresholds X = 0.3 / 0.5 / 0.75%.
2. Soft version: -5 to -10 score penalty for side against NIFTY trend instead of a hard block.
3. Day-type switch: after the first N losing CE stops on a bearish day (e.g. 2), stop CE for the rest of the day (fits with the
   daily loss limit idea).
4. Use the 15-minute regime/context flag as the direction input (it was not predictive for losses so far - re-check).
Need to measure for each: trades removed, losing P&L avoided, winners lost, net. Check also late-day stock alerts that
were against NIFTY direction.

## Action
Nothing changed in code. Added to Friday agenda (item: market-direction gate / CE vs PE by day type).
