# Decision ladder - cumulative P&L after each live rule change (replay over ALL 16 days, 26 Nov-17 Dec 2026; indexes + stocks)
Centre of the 18 Dec meeting: does each decision improve cumulative profit?  Actual alerts sent: 128, Plan A -106,720, Plan B -59,819.

| Stage (rule set replayed on all 16 days) | Alerts | Win | T1 | Plan A | Plan B | Max drawdown A |
|---|---|---|---|---|---|---|
| 0 Start (26 Nov rules: score>=70, no gates) | 130 | 55 | 43 | -95,619 | -52,566 | -111,736 |
| 1 + day-move gate 0.5% (live 27 Nov) | 130 | 55 | 43 | -95,619 | -52,566 | -111,736 |
| 2 + strict NIFTY gate (4 Dec meeting, live 7 Dec) | 98 | 44 | 34 | -52,782 | -25,789 | -106,923 |
| 3 + dead zone 0.2% (15 Dec, live 16 Dec) | 56 | 30 | 25 | +17,075 | +13,644 | -54,761 |

Marginal effect, in-sample (days before go-live) vs new days (from go-live):
- Change 2 (strict NIFTY gate): before 7 Dec +46,295 A / +26,182 B (43 -> 21 alerts); from 7 Dec -3,458 A / +592 B (87 -> 77 alerts).
- Change 3 (dead zone): before 16 Dec +69,857 A / +39,434 B (88 -> 46 alerts); from 16 Dec +0 (both days identical alerts).
- Change 1 (day-move gate): no alert changed in the replay.
=> The whole improvement is on the days the rules were chosen from. Out-of-sample (new days) effect so far: about zero.
Since 7 Dec (live days) stage 2 = -81,886 A / -36,023 B on 77 alerts; since 16 Dec stage 3 = -31,892 A / -13,456 B on 10 alerts.
Overlay (you stop taking new alerts once closed losses hit the limit, on stage 3): A +22,946 (52 alerts) vs +17,075; B +16,268 vs +13,644.
Stop-fill change (17 Dec): one trade (PATANJALI) = +1,945 A; Plan B unaffected; not in the ladder.
Friday candidates on top of stage 3 (all-days A change / since 16 Dec): no_chop_day_0_1 +20,230 / no change; morning_window_10_11 +25,235 (13 alerts only) / saves ~20.5k on 2 alerts; no_alert_after_13 +12,226 / none; no_chase_10 +2,018 / +3.9k; early_threshold_65 -24,093.
Helper: decision_ladder_replay_helper_2026-12-17.py
