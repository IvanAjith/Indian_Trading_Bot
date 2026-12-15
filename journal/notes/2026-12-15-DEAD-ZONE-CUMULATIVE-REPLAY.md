# Dead zone 0.2% vs strict gate - cumulative replay, 26 Nov - 15 Dec 2026 (12 days, in-sample)
Strict gate: 86 alerts, A -32,935 / B -17,297, max drawdown A -75,030, 6 losing days of 12.
Dead zone 0.2%: 43 alerts, A +36,921 / B +22,136, max drawdown A -22,868, 5 losing days of 12.
Blocked 42 alerts (9 T1): 14 winners (+52,850 A) wrongly blocked, 28 losers (-122,706 A) rightly blocked; net +69,856 A.
Halves: 26 Nov-7 Dec strict +30,139 vs zone +26,168; 8-15 Dec strict -63,074 vs zone +10,754. Zone gives up a little in good weeks, protects in bad ones.
Caveat: threshold chosen after seeing these days (in-sample). Helper: dead_zone_cumulative_replay_helper_2026-12-15.py
