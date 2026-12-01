# 1 Dec 2026 - advisor call the bot did not give: GVT&D 4600 CE

Call (from the advisor, ~10:00): GVT&D 4600 CE at Rs 142, T1 170 (+19.7%), T2 210 (+47.9%), SL 112 (-21.1%). T1 reached at 10:36 (~36 minutes).

Status: NOT YET VERIFIED. The day's journal, universe file and over-budget list are only saved at session end (15:12), so the cause is checked tonight. Three possible causes, in order of how to check them:
1. Not in the scan: look for GVT&D in journal/universe-2026-12-01.txt (136 names on 30 Nov, GVT&D was not among them). If absent, check whether it has options in the Angel One list and whether its option name matches the cash symbol (the universe only keeps names where both exist).
2. Over budget (UNLIKELY - user confirmed lot size 125: one lot costs Rs 17,750, under the Rs 20,000 limit; the bot's own stop is ~19% below entry = ~Rs 3,340 per lot, ~Rs 3,700 with slippage, under the Rs 4,000 cap; only the advisor's wider SL of Rs 30 = Rs 3,750 before slippage would be close): premium 142 x lot size. If one lot costs more than Rs 20,000 or worst-case loss (incl. slippage) more than Rs 4,000, the bot skips it and lists it in the 'Skipped as over budget' line of the end-of-day summary.
3. Scanned but below 70: look for a GVT&D row (silent) in the journal and its score parts (volume ratio, momentum, OI). Same early-morning volume effect as 30 Nov (stocks rarely reach 70 before ~12:00).
Result to record here after the check: ______
