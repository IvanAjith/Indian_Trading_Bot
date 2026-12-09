# 4 Dec 2026 weekly meeting - decisions, evidence and the 11 Dec follow-up

Logged 2026-12-04 (Friday, after the market). Everything below was discussed and decided in this meeting, in this order.

## 1. Live change this week (the ONE rule change)
- **Strict NIFTY-direction gate for stock alerts** (BLOCK_AGAINST_NIFTY = True). Stock call needs NIFTY >= 0 vs yesterday's close, stock put needs NIFTY <= 0. Indexes not gated; no flat zone; no strong-stock exception; blocked signals tracked silently (no heads-up); missing NIFTY data passes.
- Why it won: replay of 26 Nov - 4 Dec, same rows, four setups:
  | Setup | Alerts | Win % | T1 % | Plan A | Plan B |
  |---|---|---|---|---|---|
  | neither | 48 | 42% | 31% | -14,894 | -16,966 |
  | time tilt only | 21 | 43% | 43% | -22,326 | -17,955 |
  | **NIFTY gate only** | 22 | 55% | 45% | **+36,597** | **+13,217** |
  | both | 11 | 73% | 73% | +33,607 | +10,911 |
  Actual alerts: without gate 50 alerts, 20 wins (40%), 14 T1 (28%), A -27,895, B -24,591; with gate 24 alerts, 13 wins (54%), 10 T1 (42%), A +34,679 (+4.06% on 854,498 invested), B +9,731; max capital in open trades A 143,561 / B 71,780.
- Caveat: both rules were chosen after seeing this same week (in-sample). Only the trades of 7 Dec onwards are a real test.

## 2. Shadow runs (logged, NOT live) - to be reviewed next week
- **Time-of-day tilt** (`TIME_TILT_LIVE = False`): +5 score for entries 10:00-11:59, -5 from 12:00. Computed on every scan and stored in `score_parts.time_tilt`; no score changes. Lab candidate `time_tilt_5`. Evidence: silent trades entered 10:00-11:00 reached T1 53% (alerted 80%, 4/5); after 12:00 only 12-29%. Alone it LOST money in the replay; with the gate it raised quality (73% win) but cut profit and left 11 alerts. Needs out-of-sample proof.
- Lab candidates also replayed nightly: `morning_only_before_12`, `morning_window_10_11`, `lift_nifty_gate`, plus the older candidates.
- **Sector reference** (logged only, not used): sector, sector_chg_pct, sector_peers, sector_up_share on every trade row; `sectors.py` groups ~220 F&O stocks, >= 3 peers needed. Inconclusive so far (29 bank/financial trades).
- Heads-ups (65-69.9) stay INFORMATION ONLY, not traded. Numbers: gated heads-ups 21 trades, 38% win, 24% T1, A -27,901, B -9,920; without gate 37 trades, 32% win, A -74,674. Revisit with 60+ gated heads-ups.
- Silent winners (32 of 116 silent trades) share NO common pattern in score, RSI, volume, move, OI, side, cost; only NIFTY agreement (33% vs 20% T1) and entry time separate them. No score boost added.

## 3. Daily profit/loss limits (message only, `day_limits.py`)
- Bot keeps alerting and learning. One Telegram note per day when a plan reaches its limit, with the month-end projection (21 trading days, before charges).
- Plan A on Rs 1 lakh: lock +5,000 (Rs 1 lakh/month = about 4,760/day), loss -8,000. Plan B on Rs 50,000: lock +5,000, loss -5,000. Values in config.py (DAY_LIMIT_*). Manual real-money rule; not a bot rule change.
- Replay of Plan B on 50,000 with limits: no loss limit between 2,000 and 6,000 changed the week; low profit locks (1,500-2,500) cut profit (week 10,747 / 6,517 vs 14,566 with none); 5,000 did not hurt (15,073).

## 4. Capital planning
- Plan B (1 lot, sell at T1) on Rs 50,000, alerts only, capital-constrained replay with real timing: 22 of 24 alerts taken, 13 wins, +14,566 (skipped SBILIFE 30 Nov 14:43 and KARURVYSYA 3 Dec 13:14, both would have lost: luck). Rs 1 lakh: 24 of 24, +9,731. Plan A on 50,000: 15 of 24, +46,226; on 1 lakh: 21 of 24, +40,303.
- Rs 1 lakh -> 2 lakh in a month on Plan A is NOT supported by the data (needs peak 143,561 capital, one week repeated exactly, before charges). Plan B on Rs 50,000 is the paper starting plan; expected month about 30,000-44,000 only if next month looks like this week.

## 5. What the backend now logs (for next week's before/after)
- Every trade row: `release` (2026-12-07-nifty-gate), `gates`, `blocked_by`, `nifty_chg_pct`, sector fields, `score_parts` incl. `time_tilt`.
- `journal/blocked-<date>.jsonl`: every signal a gate stopped, with the references at that moment; its silent paper trade carries `blocked_by`.
- `change_review.py` adds to the weekly review and the nightly lab note: release before/after table (alerted and silent), what each gate blocked, sector x NIFTY table.
- After-exit watcher (`after-exit-*.jsonl`) from the MAXHEALTH case is already merged.

## 6. Still open (decide at 11 Dec or before the one-shot merge)
- Decision 4: criteria for moving to real money. Decision 5: advisor-call list with times. Data-only items: spot-path logging, trailing last-lot test, charges estimate, stop opening silent index-regime trades but keep logging readings.
- Not to do: time-adjusted volume, heads-up promotion, moving stops/targets, 1% room gate, lowering alert threshold, SENSEX/commodities.

## 7. Follow-up agenda for the 11 Dec weekly meeting
1. Release table: alerted trades before vs after 7 Dec (win %, T1 %, Plan A/B, return, capital).
2. NIFTY gate: what did it block (blocked-* and `blocked_by` trades)? Did the blocked ones win (gate cost money) or lose (gate saved money)?
3. Time tilt (shadow): replay `time_tilt_5`, `morning_only_before_12`, `morning_window_10_11` on the NEW week only. Promote ONE if it beats the gate-only live result out-of-sample.
4. Sector (logged): sector-agrees/against crossed with NIFTY. Does it add anything beyond NIFTY?
5. Daily-limit messages: did they trigger, were the values sensible?
6. Plan B on Rs 50,000: how many alerts could have been taken, actual capital-constrained P&L.
7. Heads-ups: still information only; numbers with the gate.
Merge note: all changes sit on branch claude/dazzling-lovelace-5cvomn and merge to main in ONE shot after the open decisions; the next trading session is Mon 7 Dec 09:15.

## 8. Decision 4 (logged 2026-12-04): criteria for moving to real money - APPROVED
Real money is planned for February or March 2027, not sooner. If the criteria are met earlier, the move can be brought forward with confidence. ALL must hold:
1. At least 4 weeks and 80+ alerts under the live rules, counted from the 7 Dec 2026 release.
2. Plan B positive in at least 3 of those 4 weeks, after an estimated charges figure.
3. Win rate and Target-1 rate stay near the gated week (about 50% win, 40% T1), not only the profit.
4. Biggest weekly drawdown no worse than -Rs 5,000 on Rs 50,000 of Plan B capital.
5. Ajith can follow every alert and exit alert in real time for a full week.
6. Start with 1 lot per trade, only money that can be lost; review after 2 weeks before adding size.
The weekly review should add a one-line "real-money checklist: n of 6 met" at each meeting (item 5 is Ajith's own call).

## 9. Decision 5 (logged 2026-12-04): advisor-call ledger - SKIPPED for now
No advisor-call list this period; revisit when wanted. The real-money checklist is now built into the weekly review and the nightly lab note (items 1-4 measured from 7 Dec 2026, items 5-6 are your own).

## 10. Data-only items (logged 2026-12-04) - ALL FOUR APPROVED AND BUILT (backend only)
1. Spot-path logging: `spot_path` (underlying price about once a minute while a trade is open) on every journal row.
2. Trailing last-lot test: replay only, in the nightly lab note, from after-exit-*.jsonl (alerted trades whose last lot sold at the final target); trails 8% and 12%. First read, 4 Dec real data (4 trades): -4,352 (8%) and -5,211 (12%) vs the fixed exit - trailing did NOT beat the fixed exit that day.
3. Charges estimate: `charges.py`, rates in config.py (CHARGES_*), fields est_charges_a / est_charges_b per trade; review shows Plan B after estimated charges and the real-money checklist uses the net figure. Rates are rough - correct from the broker contract note. Typical Plan B round trip about Rs 80.
4. Silent index-regime trades switched off (REGIME_OPEN_TRADES=False); regime readings still logged to regime-<date>.jsonl. Nothing else about alerts changes.

## 11. Early caution (logged 2026-12-09) - APPROVED, built (message only)
One Telegram caution per alerted trade when the premium is 8% below entry before Target 1; the stop and plan are unchanged. Every trade logs dip_marks (first time at -5/-8/-12/-15%), caution_at and caution_price; the weekly review/lab note has an Early-caution monitor table (stops vs T1 after the caution, Plan B if exited at the caution). Evidence at decision (26 Nov-8 Dec, 190 trades): warn at -8%: 92 trades, 41 hit the stop (45%), 8 reached T1 (9%), net +10,127 Plan B (alerted only +5,695); stopped trades rarely recover (3 of 23 reached T1 later). Keep/tighten/drop decided at the 11 Dec meeting and again once real data exists.

## 12. Added 9 Dec 2026
- Daily limits: separate profit and loss notes per plan; loss limit counts closed trades only (details: 2026-12-09-daily-limits-vs-intraday-swings-for-11-dec.md). Decision on Friday.
- Late-call cutoff (13:00/13:30/14:00): 2026-12-09-late-calls-time-to-target-for-11-dec.md.
- 9 Dec daily report: 2026-12-09-daily-report.md. Early window 3/4 T1 vs later alerts 0/8 (third day running).
- Early caution (-8%) live from 10 Dec: keep/tighten/drop on Friday; on 9 Dec a replay would have cut Plan B by about Rs 11,168 (3 winners dip first).
