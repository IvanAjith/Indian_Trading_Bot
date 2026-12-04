# Winner vs loser patterns - logged 2026-12-04 for the 11 Dec meeting (hypotheses, not rules)

All 166 journal trades (alerted + silent), 26 Nov - 4 Dec; "win" = reached Target 1 (46 of 166 = 28%).

## Things that separate winners from losers
- **Entry time**: 10:xx 50% (16/32), 09:xx 35%, 11:xx 35%, 12:xx 24%, 13:xx 11%, 14:xx 15%. Afternoon entries rarely win.
- **NIFTY direction (stocks)**: agrees 33% (24/72), against 17% (12/69); indexes 38% (9/24). The live gate acts on this.
- **NIFTY x time of day**: agree+morning 48%, against+morning 28%, agree+afternoon 22%, against+afternoon 10%, index+morning 47%. Both effects add up: the best group is "with NIFTY and before noon", the worst "against NIFTY after noon".
- **Stock's own move agrees with trade by >0.5% today**: 30% (38/125) vs flat/against 20% (8/41). Weaker than NIFTY and time.
- **Cheap contracts** (<Rs 10k per lot): 50% (7/14) vs 26% for Rs 10-20k and 22% for Rs 20k+ (small sample).
- **OI flat**: 44% (7/16) vs long/short build-up 24-27%: build-up gave no edge.
- Good days (30 Nov, 2 Dec: 40%) vs bad days (26 Nov 18%, 27 Nov 10%).

## Things that do NOT separate them
- Score band (60-64: 32%, 65-69: 22%, 70-74: 29%, 75+: 25%), RSI, volume ratio, option side (CE 26% vs PE 30%), index vs stock overall.
- Winners reach about +26% peak and dip about -2%; losers peak +4% and dip -13% - that is outcome, not usable at entry.

## For the meeting
- Test next week, out of sample: time tilt (shadow, parts.time_tilt), NIFTY x time cells, cheap-contract effect, "stock move agrees" effect. One week = 166 trades: treat every number as a hint.
