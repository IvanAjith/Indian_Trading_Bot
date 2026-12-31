# Weekly meeting pack - Thursday 31 Dec 2026 (held early: 1 Jan is a market holiday; numbers to 31 Dec)

Standing format: WEEKLY-MEETING-FORMAT.md. Every number is replay on journal rows (alerted + silent + pkg_twin); package rules were chosen on data to 22 Dec, so 28-30 Dec are the only out-of-sample days (flagged below). User's test for success (31 Dec): **a positive Plan B week AFTER charges, with fewer, better calls** - missing 1,000-3,000 against another rule set is acceptable.

## 0. The one-minute view
- Package live 28-31 Dec: 13 alerts, 9 reached T1, 2 losses; A +48,568, B +21,803, after charges +20,803 (+11.4% on invested). Out-of-sample, 4 days, one of them a +49.6k day; 31 Dec was one loss (ICICIGI -1,295) on a flat day.
- Correction to what I said on 30 Dec: the 'revisit trigger' was 'Plan B more than Rs 3,000 below the old rules'; the actual gap after charges is Rs 7,793 (package +20,803 vs old rules replay +28,596, 4 sessions). You said that gap is acceptable as long as every week is positive after charges, so the trigger is not treated as failed unless a week turns negative; the data is below so you can confirm.
- Over all 6 weeks the package is positive after charges in 6 of 6 weeks, the rules before it in 4 of 6.

## 1. What we learned (results by release)
| Set | Alerts | T1 | Plan A | Plan B (return) | Plan B after charges | Weeks positive (after charges) | Worst day (B) | Plan B on Rs 50k with real timing | Max open together |
|---|---|---|---|---|---|---|---|---|---|
| 0 no gates (score 70, cutoff 14:45) | 205 | 41% | -44,321 | -30,756 (-1.0%) | -45,989 | 2 of 6 | -23,068 | -16,502 (144 of 205) | 13 |
| 1 + day-move 0.5% + NIFTY strict gate | 161 | 43% | -1,021 | -4,746 (-0.2%) | -16,563 | 4 of 6 | -20,197 | -1,339 (121 of 161) | 12 |
| 2 + dead zone 0.2% (live until 27 Dec) | 117 | 51% | +72,287 | +36,010 (+2.3%) | +27,498 | 4 of 6 | -11,346 | +23,789 (96 of 117) | 12 |
| 3 + package (live from 28 Dec) | 56 | 73% | +129,031 | +68,114 (+8.7%) | +63,916 | 6 of 6 | -2,959 | +51,459 (48 of 56) | 8 |

Weekly Plan B after estimated charges (replay): 
| Week of | Rules before the package: alerts / T1 / losses / B after charges | Package: alerts / T1 / losses / B after charges |
|---|---|---|
| 23 Nov | 1 / 1 / 0 / +1,836 | 1 / 1 / 0 / +1,836 |
| 30 Nov | 15 / 6 / 8 / +6,005 | 5 / 4 / 1 / +8,648 |
| 7 Dec | 25 / 15 / 7 / +26,423 | 16 / 11 / 4 / +19,617 |
| 14 Dec | 26 / 11 / 14 / -17,732 | 10 / 7 / 3 / +4,362 |
| 21 Dec | 32 / 14 / 17 / -17,630 | 11 / 9 / 2 / +8,651 |
| 28 Dec (4 sessions) | 18 / 13 / 3 / +28,596 | 13 / 9 / 2 / +20,803 |
Per alert (Plan B before charges): package +1,250 (alerts per day 3.1, 11 losing alerts of 55, average loser -1,974, average winner +2,056) against +316 for the rules before it (116 alerts, 5.5 per day, 48 losers, average loser -1,866). Month at 21 sessions: package about 65 alerts; weekly Plan B after charges ranged +1,836 to +21,531 (average of the last five full weeks about +12,500); the rules before it ranged -17,732 to +29,324.

Blocked-signal log (30 Dec): 35 blocked lines: 12 dead zone, 11 put/NIFTY -0.5%, 9 volume floor, 2 premium floor, 1 against the day's move; 9 would have alerted under the old rules and all but one of those won (replay).

## 2. Winners vs losers (alerted trades, package era)
Winners 11 of 12 alerts; the one loss is AMBUJACEM PE (29 Dec, a stale price: contract volume 0, fixed). Nothing separates winners from losers inside 12 trades; what the winners shared: NIFTY clearly against the trade for 30+ minutes before the alert, volume 0.9-2.5x, premium Rs 5.7-208, and (puts) a 3-16% fall of the stock that day.

## 3. Silent winners vs silent losers
Silent rows are mostly score 60-64 puts on bearish days. 28 Dec: 11 of 23 silent T1 (all gated). 29 Dec: 19 of 33 (penny premiums). 30 Dec: 40 of 70 (57%). On days with NIFTY <= -0.3% stock puts at premium >= Rs 5 scored 60-64.9 reached T1 47% (98 trades, A +14,530) against 37% at 70+ (38 trades, A -40,073) - hypothesis (in-sample).
3b. Pattern ledger: see PATTERN-LEDGER.md (28-30 Dec entries): replicated - alerts come after their silent twin has moved; penny premiums make most silent winners; the NIFTY gate releases many correlated puts at once; expiry-day contracts spike and reverse.

## 4. Recommendations (each with the 'do nothing' alternative)

Package tweaks, replay on all rows (one change each):

| Set | Alerts | T1 | Plan A | Plan B (return) | Plan B after charges | Weeks positive (after charges) | Worst day (B) | Plan B on Rs 50k with real timing | Max open together |
|---|---|---|---|---|---|---|---|---|---|
| package as live | 56 | 73% | +129,031 | +68,114 (+8.7%) | +63,916 | 6 of 6 | -2,959 | +51,459 (48 of 56) | 8 |
| put rule NIFTY <= -0.3% (not -0.5%) | 63 | 71% | +137,569 | +68,748 (+7.9%) | +64,059 | 6 of 6 | -4,356 | +52,424 (55 of 63) | 8 |
| put rule NIFTY <= -0.4% | 61 | 74% | +142,696 | +71,312 (+8.4%) | +66,741 | 6 of 6 | -4,356 | +54,988 (53 of 61) | 8 |
| volume floor 0.5x (not 0.8x) | 68 | 68% | +127,211 | +69,915 (+7.3%) | +64,824 | 6 of 6 | -2,959 | +55,909 (55 of 68) | 10 |
| put -0.3% + volume 0.5x | 77 | 65% | +121,600 | +63,397 (+5.9%) | +57,665 | 5 of 6 | -5,316 | +49,721 (64 of 77) | 10 |
| premium floor Rs 3 (not 5) | 57 | 74% | +130,088 | +69,247 (+8.8%) | +64,987 | 6 of 6 | -2,959 | +52,593 (49 of 57) | 8 |
| early score 65 -> 70 (no early rule) | 52 | 67% | +95,474 | +47,846 (+6.5%) | +43,941 | 5 of 6 | -3,727 | +31,191 (44 of 52) | 8 |
| no 13:30 cutoff (14:45) | 65 | 66% | +129,112 | +69,055 (+7.5%) | +64,171 | 6 of 6 | -2,959 | +52,400 (57 of 65) | 8 |

| # | Recommendation | Evidence | Trade-off | Do nothing alternative |
|---|---|---|---|---|
| R1 | Stock-put rule NIFTY <= -0.4% (from -0.5%) | replay +2,800 B after charges, 60 alerts vs 55, worst day -4,356 vs -2,959; 30 Dec put alerts would have been 35 min earlier | more alerts, bigger worst day; in-sample | keep -0.5% |
| R2 | Volume floor 0.5x (from 0.8x) | +900 B after charges, T1 69% vs 75% | weaker T1; combining with R1 makes the week worse | keep 0.8x |
| R3 | Cap simultaneous open alerts (e.g. 4) | 8 open at once on 30 Dec; on a Rs 50k account the bot could take 6 of 10 anyway | would drop late alerts in a rally | none (watch the max-open column) |
| R4 | Minimum contract liquidity about 50 lots traded | only RVNL (14 lots) failed; the other 9 alerts had 161+ lots | none visible | keep volume >= 1 |
| R5 | Sanity guard on silent index-trigger quotes (data only) | FINNIFTY 30 Dec at Rs 3,515 (bad quote) spoils the silent footer | none | accept the footer error |
| R6 | NIFTY index alerts: choose a trigger (vwap_flip best so far) | silent index triggers table in the lab report | few samples | wait 1-2 weeks more (user decision 24 Dec) |
Not recommended: no 13:30 cutoff (T1 67% vs 75%), early score 70 (B after charges -20,000), premium floor Rs 3 (+1,000, within noise).

## Decisions taken at the meeting: see 2026-12-31-DECISIONS-AND-YEAR-REVIEW.md

## 5. Earlier discussions - still valid?
| Item | Status |
|---|---|
| NIFTY gate + 0.2% dead zone | still valid (ladder step 2: B after charges +28,226 vs -15,835 before it) |
| Package (65 early / volume 0.8-10 / no alerts from 13:30 / premium >= 5 / puts need NIFTY <= -0.5) | still valid; out-of-sample 3 days positive; revisit only if a week is negative after charges (user, 31 Dec) |
| Next-expiry roll (stocks within 2 days of the monthly expiry use next month) | live; inactive until 25 Jan 2027 |
| Stale-contract guard (volume and OI >= 1) | live from 30 Dec; proposal R4 to raise it |
| Daily limits / protect notes, early caution, silent index tests | unchanged, messages only |
| Full-risk-reward (stop 20 / T1 +15) | still valid (24 Dec grid) |
| Expiry-day T1 spike / two-reading confirmation | needs data (29 Dec TATACONSUM); roll covers the last two sessions from January |
| 'Score floor on bearish days' hypothesis | needs more data |
| 'Stop alerts after loss limit' | rejected (paper trading) - stays rejected |

## 6. Combinations that can go live next session
Single: R1 alone; R2 alone; R4 alone. Combined R1 + R2 is worse than either (B after charges 58,394). Recommended live set: R4 (liquidity floor, protects against thin contracts) and nothing else; R1 as a shadow.

## 7. Money if we apply them
See the tables in section 1 and 4: B after charges per week, worst day, 'Plan B on Rs 50k with real timing' column (the capital-constrained number), max open together. Week-to-week range of the package: +1,836 to +20,803 after charges (this week so far). Realistic ceiling: Rs 50k account for Plan B and Rs 100k for Plan A cannot take every alert on a day like 30 Dec (6 of 10 and 5 of 10).

## 8. Decisions needed
1. Confirm the success test: positive Plan B week after charges (instead of the Rs 3,000 gap rule).
2. R4 live (liquidity floor ~50 lots)? R1 live or shadow? R3? R5 (data only)?
3. Next-expiry roll and NIFTY alerts: nothing live; keep observing.
4. One merge before Monday 4 Jan.
Not decided yet: the Thursday 31 Dec and Friday 1 Jan sessions (refresh the tables with: python journal/notes/opt_30dec/pack_numbers.py <repo> <journal>).
