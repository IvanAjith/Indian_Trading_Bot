# Day-by-day P&L (alerted trades, paper) with the rule version live that day

Plan A = full plan, Plan B = 1 lot sold at T1; % = profit / money invested that day; Success = reached at least T1; B net = after estimated charges. Regenerate with day_by_day_helper.py after every session.

| Date | Alerts | T1 | Success | Plan A | A % | Plan B | B % | B net | Cum A | Cum B | Cum B net | Version live |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-26 | 6 | 1 | 17% | -₹1,806 | -0.7% | -₹2,657 | -2.2% | -₹2,657 | -₹1,806 | -₹2,657 | -₹2,657 | baseline v2 - no NIFTY gate |
| 2026-11-27 | 2 | 0 | 0% | -₹18,800 | -20.4% | -₹9,400 | -20.4% | -₹9,400 | -₹20,607 | -₹12,057 | -₹12,057 | baseline v2 - no NIFTY gate |
| 2026-11-30 | 7 | 3 | 43% | +₹11,018 | +4.7% | +₹4,793 | +4.7% | +₹4,793 | -₹9,588 | -₹7,264 | -₹7,264 | baseline v2 - no NIFTY gate |
| 2026-12-01 | 3 | 1 | 33% | -₹549 | -0.5% | -₹1,588 | -2.9% | -₹1,588 | -₹10,137 | -₹8,853 | -₹8,853 | baseline v2 - no NIFTY gate |
| 2026-12-02 | 3 | 1 | 33% | +₹9,758 | +10.1% | +₹4,879 | +10.1% | +₹4,879 | -₹380 | -₹3,974 | -₹3,974 | baseline v2 - no NIFTY gate |
| 2026-12-03 | 13 | 2 | 15% | -₹26,284 | -5.7% | -₹15,722 | -6.8% | -₹15,722 | -₹26,664 | -₹19,696 | -₹19,696 | baseline v2 - no NIFTY gate |
| 2026-12-04 | 16 | 6 | 38% | -₹1,231 | -0.2% | -₹4,895 | -1.8% | -₹4,895 | -₹27,895 | -₹24,591 | -₹24,591 | baseline v2 - no NIFTY gate |
| 2026-12-07 | 8 | 3 | 38% | +₹9,496 | +3.3% | +₹2,999 | +2.1% | +₹2,353 | -₹18,399 | -₹21,592 | -₹22,238 | 2026-12-07-nifty-gate (against_day_move_0.5, nifty_strict) |
| 2026-12-08 | 9 | 7 | 78% | +₹18,602 | +6.8% | +₹11,252 | +8.5% | +₹10,567 | +₹202 | -₹10,340 | -₹11,671 | 2026-12-07-nifty-gate (against_day_move_0.5, nifty_strict) |
| 2026-12-09 | 12 | 3 | 25% | -₹13,587 | -3.6% | -₹5,367 | -2.8% | -₹6,278 | -₹13,385 | -₹15,707 | -₹17,949 | 2026-12-07-nifty-gate (against_day_move_0.5, nifty_strict) |
| 2026-12-10 | 5 | 0 | 0% | -₹7,607 | -5.3% | -₹3,804 | -5.3% | -₹4,167 | -₹20,992 | -₹19,510 | -₹22,115 | 2026-12-07-nifty-gate (against_day_move_0.5, nifty_strict) |
| 2026-12-11 | 8 | 6 | 75% | +₹18,304 | +7.5% | +₹10,225 | +8.4% | +₹9,606 | -₹2,687 | -₹9,285 | -₹12,509 | 2026-12-07-nifty-gate (against_day_move_0.5, nifty_strict) |
| 2026-12-14 | 10 | 2 | 20% | -₹33,436 | -10.6% | -₹16,881 | -10.7% | -₹17,621 | -₹36,123 | -₹26,165 | -₹30,131 | 2026-12-07-nifty-gate (against_day_move_0.5, nifty_strict) |
| 2026-12-15 | 16 | 3 | 19% | -₹38,705 | -7.5% | -₹20,197 | -7.8% | -₹21,402 | -₹74,828 | -₹46,363 | -₹51,533 | 2026-12-07-nifty-gate (against_day_move_0.5, nifty_strict) |
| 2026-12-16 | 7 | 1 | 14% | -₹23,315 | -13.5% | -₹11,346 | -13.2% | -₹11,820 | -₹98,143 | -₹57,708 | -₹63,353 | 2026-12-16-dead-zone (against_day_move_0.5, nifty_dead_zone_0.2) |
| 2026-12-17 | 3 | 1 | 33% | -₹8,577 | -12.3% | -₹2,111 | -6.0% | -₹2,314 | -₹106,720 | -₹59,819 | -₹65,667 | 2026-12-16-dead-zone (against_day_move_0.5, nifty_dead_zone_0.2) - moved stops now fill at the stop level (17 Dec) |
| 2026-12-18 | 11 | 8 | 73% | +₹15,671 | +5.2% | +₹7,983 | +5.3% | +₹7,172 | -₹91,049 | -₹51,835 | -₹58,495 | 2026-12-16-dead-zone (against_day_move_0.5, nifty_dead_zone_0.2) |
| 2026-12-21 | 9 | 5 | 56% | +₹1,695 | +0.9% | -₹632 | -0.7% | -₹1,227 | -₹89,354 | -₹52,468 | -₹59,722 | 2026-12-16-dead-zone (against_day_move_0.5, nifty_dead_zone_0.2) |
| 2026-12-22 | 14 | 7 | 50% | -₹17,739 | -7.5% | -₹6,111 | -5.1% | -₹6,983 | -₹107,093 | -₹58,578 | -₹66,705 | 2026-12-16-dead-zone (against_day_move_0.5, nifty_dead_zone_0.2) - volume_raw logging added (data only) |
| 2026-12-23 | 1 | 0 | 0% | -₹2,860 | -19.8% | -₹1,430 | -19.8% | -₹1,489 | -₹109,953 | -₹60,008 | -₹68,194 | 2026-12-16-dead-zone (against_day_move_0.5, nifty_dead_zone_0.2) - run cancelled 12:14, restarted 12:19; 0 alerts before 12:14 |
| 2026-12-24 | 8 | 2 | 25% | -₹16,882 | -13.3% | -₹7,446 | -11.7% | -₹7,931 | -₹126,835 | -₹67,455 | -₹76,125 | 2026-12-16-dead-zone (against_day_move_0.5, nifty_dead_zone_0.2) - NIFTY -1.0% bearish day; package shadow day 2 |
| 2026-12-29 | 2 | 1 | 50% | +₹239 | +0.8% | +₹495 | +3.4% | +₹373 | -₹126,596 | -₹66,960 | -₹75,752 | 2026-12-28-package (against_day_move_0.5, nifty_dead_zone_0.2, pkg_early65, pkg_vol0.8-10, pkg_premium5, pkg_put_nifty0.5) - expiry day; TATACONSUM T1 spike, AMBUJACEM stale-contract alert (guard merged after the session) |
| 2026-12-30 | 10 | 8 | 80% | +₹49,624 | +15.6% | +₹21,956 | +13.8% | +₹21,158 | -₹76,972 | -₹45,004 | -₹54,594 | 2026-12-28-package (against_day_move_0.5, nifty_dead_zone_0.2, pkg_early65, pkg_vol0.8-10, pkg_premium5, pkg_put_nifty0.5) - first January-series day; 8 puts 12:49-13:25 after NIFTY crossed -0.5%; package check revisit trigger met |
| 2026-12-31 | 1 | 0 | 0% | -₹1,295 | -3.5% | -₹648 | -3.5% | -₹728 | -₹78,267 | -₹45,651 | -₹55,323 | 2026-12-28-package (against_day_move_0.5, nifty_dead_zone_0.2, pkg_early65, pkg_vol0.8-10, pkg_premium5, pkg_put_nifty0.5) - flat day; 1 alert (ICICIGI CE, loss); dead zone blocked 10 puts |
