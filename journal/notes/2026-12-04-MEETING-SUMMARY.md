# Weekly meeting summary - Friday 4 Dec 2026

**Live from Mon 7 Dec (one change):** strict NIFTY-direction gate for STOCK alerts (call needs NIFTY >= 0, put needs NIFTY <= 0; indexes not gated; blocked signals tracked silently). Replay of the week: without gate -Rs 14,894 (Plan A), with gate +Rs 36,597; actual alerts 50 -> 24, win 40% -> 54%, T1 28% -> 42%.

**Shadow runs (logged, not live):** time-of-day tilt (+5 for 10:00-11:59, -5 from 12:00; alone it lost money, with the gate it gave 73% win but only 11 alerts); sector reference (logged only); lab candidates morning_only_before_12 and morning_window_10_11.

**Information only:** heads-ups (65-69.9) stay untraded (gated: 21 trades, 38% win, A -27.9k). Silent winners share no common pattern except NIFTY agreement and entry time (10:00-11:00 best, after 12:00 weakest).

**Limits / capital:** daily profit/loss limit is a one-per-day Telegram message only (Plan A on Rs 1 lakh: +5,000 / -8,000; Plan B on Rs 50,000: +/-5,000). Plan B on Rs 50,000: 22 of 24 alerts taken, +14,566 in the replay (luck-assisted; fair expectation about +9.7k). Rs 1 lakh -> 2 lakh in a month is not supported.

**Real money (decision 4):** planned Feb/Mar 2027; criteria: 4+ weeks and 80+ alerts since 7 Dec, Plan B positive 3 of 4 weeks after charges, win/T1 near 50%/40%, worst week >= -5,000, follow alerts live, start with 1 lot. The weekly review now prints a "criteria met" checklist.

**Data-only (built):** spot-path logging, charges estimate (est_charges_a/b, net B), trailing last-lot replay (4 Dec: trailing did worse), silent index-regime trades off. Advisor-call ledger skipped for now.

**Backend:** every row stamped release 2026-12-07-nifty-gate + gates + references; blocked-<date>.jsonl; change_review before/after tables.

**11 Dec agenda:** release before/after; what the gate blocked; replay time-tilt candidates on the NEW week only (promote at most one); sector x NIFTY; limit messages; Plan B on Rs 50,000 with timing; heads-ups with the gate; checklist progress.

**Readiness (4 Dec, pre-merge):** compile OK; full-day simulations NIFTY +0.5% / -0.5% / flat all clean (no errors, no alerts after 14:45); rule lab, weekly review and checklist run on a copy of the journal; merge into main is clean (main is an ancestor of the branch). Merge must happen before Mon 7 Dec 09:15.
