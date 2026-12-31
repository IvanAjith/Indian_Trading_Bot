# Decisions of the 31 Dec 2026 weekly meeting + 2026 review (period reset)

## Decisions (user, 31 Dec)
1. **Keep the package exactly as it is** (volume band, early 65, no alerts from 13:30, premium >= Rs 5, stock puts need NIFTY <= -0.5%, dead zone 0.2%). A small loss on a flat day is acceptable because the package avoids bigger ones; the bearish day (30 Dec) was very profitable.
2. **Go live: contract must have traded >= 50 lots today** (ALERT_MIN_CONTRACT_LOTS = 50, merged by the user before Monday 4 Jan). Reason: RVNL (14 lots) was not advisable.
3. **Everything else: shadow learning in the back end only, nothing added to the package** (put rule -0.4%, volume 0.5x, cap on open alerts, index quote sanity check, NIFTY index alerts).
4. **Period reset:** week/month/year to date end today. From Monday 4 Jan 2027 WTD, MTD and a new YTD row start fresh (the 'Package' row keeps counting from 28 Dec). Treat this note as the 2026 year review.
5. **Every summary and weekly meeting now carries 'What the package saved'** (table in the daily lab report `rule_lab.package_saving_lines`, and in each daily/weekly report I write): the same days replayed with the package, with the rules before it (dead zone, no package) and with no gates at all.
6. NIFTY index alerts: change nothing; silent study continues (see below).

## 2026 review (journal starts 26 Nov, 17 sessions with alerts) - replay, before charges
## What the package saved (replay of the same days; before charges)

| Period | Package: calls / Plan A / Plan B | Before the package (dead zone, no package): calls / Plan A / Plan B | Saved vs before (A / B) | No gates at all: calls / Plan A / Plan B | Saved vs no gates (A / B) |
|---|---|---|---|---|---|
| Today | 1 / -₹1,295 / -₹648 | 1 / -₹1,295 / -₹648 | ₹0 / ₹0 | 4 / -₹20,528 / -₹10,264 | +₹19,234 / +₹9,617 |
| Week to date | 13 / +₹48,568 / +₹21,803 | 18 / +₹75,327 / +₹30,002 | -₹26,759 / -₹8,198 | 22 / +₹58,046 / +₹21,362 | -₹9,479 / +₹442 |
| Month to date | 53 / +₹118,361 / +₹61,958 | 111 / +₹64,025 / +₹31,059 | +₹54,335 / +₹30,900 | 197 / -₹45,436 / -₹32,134 | +₹163,797 / +₹94,092 |
| Year to date | 56 / +₹129,031 / +₹68,114 | 117 / +₹72,287 / +₹36,010 | +₹56,743 / +₹32,104 | 205 / -₹44,321 / -₹30,756 | +₹173,351 / +₹98,870 |
| Package era (from 2026-12-28) | 13 / +₹48,568 / +₹21,803 | 18 / +₹75,327 / +₹30,002 | -₹26,759 / -₹8,198 | 22 / +₹58,046 / +₹21,362 | -₹9,479 / +₹442 |
| All history | 56 / +₹129,031 / +₹68,114 | 117 / +₹72,287 / +₹36,010 | +₹56,743 / +₹32,104 | 205 / -₹44,321 / -₹30,756 | +₹173,351 / +₹98,870 |

Live alerted totals since 26 Nov: Plan A -Rs 78,267 (-1.4%), Plan B -Rs 45,651 (-1.7%), success 39% (71/184); package era 28-31 Dec: A +48,568, B +21,803 (+11.4%), 9 of 13 reached T1. The 2026 history is mostly the weaker rule sets; the package replay is in-sample for 26 Nov-24 Dec.

## NIFTY index study (back end, no alerts)
- Alerted NIFTY calls: 6 in 26 Nov-8 Dec, all CE, 5 reached T1 (the 6th +435). None since 8 Dec: the index score (daily RSI/EMA, volume fixed at 1.0, CE-leaning bias) has stayed at 60-69, below the 70 threshold.
- Silent daily-signal rows: 31 (17 CE), scores up to 69, 11 reached T1, Plan B -Rs 25,214.
- Silent intraday triggers (40 trades over 14 days): range_break 18 trades, 11 T1, Plan B +3,093; prev_level_break 11, 5 T1, -2,811; vwap_flip 11, 5 T1, -3,275. Too few trades to promote anything; keep collecting.
