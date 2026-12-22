# Full search on all discussions + data (26 Nov - 22 Dec 2026, 19 sessions) - final package
Everything discussed since 26 Nov was replayed on the current live rules (score 70, day-move gate 0.5%, strict NIFTY gate with 0.2% dead zone, stop ~20%, T1 +15%, T2 +30%, no alerts after 14:45, forced exit 15:10). Two replay methods: (a) journal-recorded outcomes through rule_lab (official numbers); (b) path replay on 1-minute premium paths (lets stop, target, break-even and time exit change; slightly optimistic, no monitor gaps). Plan B = 1 lot sold at T1. Charges assumed Rs 80 (B) / Rs 140 (A) per alert round trip in method (b).

## Answer
Recommended package (lab candidate package_final_22dec): (1) score 65 before 11:00 (70 after), stocks; (2) stock volume ratio 0.8x-10x (drops weak volume and stale/implausible readings); (3) no alerts from 13:30; (4) option premium at least Rs 5; (5) a stock put needs NIFTY at -0.5% or lower (calls keep the +0.2% rule). Stop 20% and Target 1 +15% unchanged; T1 +20% stays a shadow row.
Official replay (journal outcomes): live 90 alerts, Plan A +16,702 (0.7%), Plan B +14,884 (1.2%) -> package 38 alerts, 76% reached T1 (29 wins), Plan A +76,730 (6.7%), Plan B +42,520 (7.7%). Weekly Plan B net of charges: live +8/+26/-18/-9k, package +10/+20/+4/+5k.
Path replay (stock alerts with paths): live 87 alerts B net +5,229 (0.4%), A net +6,008, max drawdown (daily, B) -25,380, worst week -19,150, worst day -9,054; package 35 alerts, 66% T1, 9% stop, B net +38,560 (7.3%), A net +70,925 (6.7%), max drawdown -2,821, worst week +4,785, worst day -2,821. Rs 50,000 account sequenced by entry/exit time (1 lot each, cash limited): live +23% (78 of 87 taken, 9 skipped for cash), package +77% (35 of 35 taken). A Plan B loss limit of Rs 5,000 on top adds nothing once the quality filters are on (never reached).
Variants: + T1 +20%: B +37,676 (7.1%), A +82,653 (7.8%), one stop wipes 1.00 T1 wins (vs 1.30), T1 rate 66% -> 54%. Package without min-premium and put-NIFTY rules (P3): B +39,534 (6.5%). Earlier package_22dec (cutoff 13:00, no premium/put rules): B +35,659 (5.5%).

## How reliable
- Selection used the same days it is judged on (in-sample). Bootstrap over days (4,000 resamples): the package beats live in 97% of resamples, median gain +33.5k, 5th percentile +3.5k; 12 of 19 sessions better, 3 worse, 4 same. The bootstrap does not remove selection bias.
- Automatic search does NOT generalise: leave-one-week-out (choose on 3 weeks, test on the 4th): unconstrained greedy search -22,901 vs live +5,229; a constrained menu search +3,664 vs live +5,229. Train-only (26 Nov-10 Dec) greedy gave -5,022 on 11-22 Dec (still better than live -15,221 but negative). So there is no hidden optimum to dig out of 19 days; the package is built from mechanisms with repeated evidence (morning entries, weak volume, afternoon time-to-target, tiny premiums, weak-trend puts), each improving 3 of 4 weeks, not from fitted decimals.
- The package gives up profit in the best week: 7-11 Dec live +27.3k vs package +20.5k (call-friendly week). It protects the losing weeks (14-18 Dec -19.2k -> +4k; 21-22 Dec -9k -> +5k).
- Regime risk: 14 of the 18 recent days were bearish; the put rule (NIFTY <= -0.5) and early-65 were tuned there. A strongly bullish run is the untested case (calls need NIFTY >= +0.2% as before).

## What was tested (all lab candidates + extra entry/exit grids; full table in allcands below)
Kept: early threshold 65 before 11:00 (3 of 4 weeks with the rest), volume band 0.8-10x (quality_vol_08 + stale volume cap), cutoff 13:30 (13:30 is better in 4/4 weeks; 13:00 3/4; 12:00 3/4 but fewer alerts), premium >= 5 (3/4 weeks, +17k mostly 14-18 Dec), puts need NIFTY <= -0.5 (3/4 weeks).
Rejected: NIFTY gate off (-56.7k: keep gate); dead zone 0.1/0.3/0.4/0.5 (0.2 is best or equal; 0.5 hurts best week); stricter day-move gate 0.3/0.8/off (no change); no-chase NIFTY 0.8-1.2 (1/4 weeks); no short-buildup (strong in-sample but deletes almost every put: 18 test trades, +0.7k); score threshold 68/72/73/75 (unstable: 73 gives 25 alerts, +4k test); chop filter (2/4); momentum >= 60, OI must agree, 15-min EMA agree (no gain); start 09:50/10:00 (worse); stop 15% (worse 4/4 weeks, -17k) and 25% (worse 4/4); Target 1 +12/+20/+25 (+20 small gain 3/4 weeks, keep as shadow); T2 multiples; break-even stop after +6/8/10/12% (neutral to worse); earlier time exit 14:30/14:00 (worse); index triggers as NIFTY alerts (22 trades: Plan B +5.0k net, bearish ones -1.9k, bullish +6.9k: not worth alerting at 1 lot; BANKNIFTY/FINNIFTY cost 13-18k per lot and cannot be Plan A on 50k); daily loss limit overlay (adds nothing after filters); sell-half Plan A (decided earlier: Plan A only, not a profit lever).
Open items for Thursday: confirm 13:30 vs 13:00; whether to also move T1 to +20%; protect-note behaviour (2 of 2 days better when exiting at the note); keep-the-good-blocked-calls (calls on a falling NIFTY, e.g. FORCEMOT +7.2k, LAURUSLABS +2.4k) - not solved, data only; alert-after-the-move (ADANIENSOL, KARURVYSYA) - no_chase_10 tested, 1/4 weeks, not included; real-money checklist still 1 of 4.

## Pre-registered check after go-live
Run 2 weeks (10 sessions). Success = Plan B net after charges above the live-rules replay for the same days AND return on invested >= 3% AND T1 rate >= 50%. Failure (any): Plan B net below the live replay by more than Rs 3,000, or 2 losing weeks. Everything the package blocks stays silently tracked, so the data keeps coming.

## Helpers
opt_22dec/{eng,search,lowo,weekly,atoms,final,idx,boot,allcands}.py. Candidate: package_final_22dec in rule_lab.py.

## All lab candidates on the live rules (journal outcomes)
| Candidate (on top of live) | Alerts | Plan B (return) | Plan A | Plan B net of charges by week | Weeks better than live |
|---|---|---|---|---|---|
| LIVE now | 90 | +14884 (1.2%) | +16702 | +8/+26/-18/-9k | 0/4 |
| no_alert_after_13 | 68 | +19690 (2.1%) | +37021 | +12/+21/-14/-5k | 3/4 |
| no_alert_after_14 | 80 | +12665 (1.2%) | +15045 | +7/+25/-17/-9k | 1/4 |
| morning_only_before_12 | 45 | +20157 (3.3%) | +40645 | +8/+20/-10/+0k | 2/4 |
| morning_window_10_11 | 17 | +23897 (10.0%) | +59591 | +5/+17/-2/+3k | 2/4 |
| time_tilt_5 | 61 | +22398 (2.7%) | +51560 | +5/+16/-12/+8k | 2/4 |
| rsi_cap_65 | 43 | +7075 (1.1%) | +9682 | -2/+7/-2/+1k | 2/4 |
| stretched_penalty_10 | 71 | +413 (0.0%) | +63 | +2/+18/-14/-11k | 1/4 |
| continuation_bonus_10 | 98 | +2221 (0.2%) | -6054 | +4/+24/-24/-8k | 1/4 |
| oi_must_agree | 85 | +10858 (0.9%) | +9382 | +2/+24/-15/-7k | 2/4 |
| move_1pct_with_trade | 80 | +14000 (1.3%) | +19708 | +2/+25/-11/-8k | 2/4 |
| volume_credit_only_if_move_agrees | 88 | +11779 (1.0%) | +10492 | +2/+26/-15/-9k | 1/4 |
| daily_price_vs_ema9 | 90 | +14884 (1.2%) | +16702 | +8/+26/-18/-9k | 0/4 |
| daily_ema_gap_1pct | 79 | +13827 (1.3%) | +19197 | +9/+23/-17/-8k | 3/4 |
| continuation_late_day | 104 | -10578 (-0.7%) | -34984 | +6/+13/-27/-12k | 0/4 |
| room_to_level_1pct | 4 | +3777 (8.4%) | +10601 | +1/+1/+0/+1k | 2/4 |
| alert_score_73 | 26 | +21337 (5.5%) | +40855 | +5/+8/+9/-3k | 2/4 |
| nifty_with_trade | 90 | +14884 (1.2%) | +16702 | +8/+26/-18/-9k | 0/4 |
| lift_nifty_gate | 169 | -46520 (-1.8%) | -89568 | -19/+11/-49/-3k | 1/4 |
| nifty_flat_zone_0_2 | 144 | -41084 (-1.9%) | -81400 | -10/+13/-47/-9k | 0/4 |
| nifty_dead_zone_0_1 | 104 | +9798 (0.7%) | +6410 | +6/+25/-21/-9k | 0/4 |
| nifty_dead_zone_0_2 | 90 | +14884 (1.2%) | +16702 | +8/+26/-18/-9k | 0/4 |
| no_chop_day_0_1 | 62 | +16119 (2.1%) | +25485 | +10/+23/-13/-9k | 2/4 |
| dead_zone_0_2_no_chop | 62 | +16119 (2.1%) | +25485 | +10/+23/-13/-9k | 2/4 |
| package_final_22dec | 38 | +42520 (7.7%) | +76730 | +10/+20/+4/+5k | 3/4 |
| package_22dec | 56 | +27996 (3.8%) | +42048 | +5/+13/-1/+7k | 2/4 |
| stale_volume_block_10 | 89 | +17671 (1.4%) | +22276 | +8/+26/-18/-6k | 1/4 |
| stale_volume_neutral_10 | 89 | +17671 (1.4%) | +22276 | +8/+26/-18/-6k | 1/4 |
| quality_vol_08 | 67 | +25696 (2.7%) | +40161 | +6/+17/-1/-2k | 2/4 |
| quality_vol_no_short_buildup | 38 | +32864 (5.5%) | +61505 | +11/+19/+2/-2k | 3/4 |
| quality_vol_morning_calls_or_strong_put | 40 | +24985 (4.5%) | +47675 | +11/+12/+4/-5k | 3/4 |
| strict_gate_no_dead_zone | 132 | -24548 (-1.3%) | -53154 | +9/+11/-46/-9k | 1/4 |
| no_chase_10 | 78 | +14907 (1.4%) | +21730 | +8/+26/-21/-3k | 1/4 |
| early_threshold_65 | 99 | +22901 (1.7%) | +20346 | -2/+25/-11/+3k | 2/4 |
| momentum_part_min_60 | 85 | +10558 (0.9%) | +9131 | +8/+23/-17/-11k | 2/4 |
| min_premium_10 | 55 | +14310 (1.8%) | +19765 | +1/+18/-3/-5k | 2/4 |
| intraday_15m_must_agree | 88 | +6930 (0.6%) | +6837 | +2/+26/-18/-10k | 0/4 |
| window_0950_1430 | 79 | +13045 (1.2%) | +28412 | +7/+26/-17/-9k | 1/4 |
