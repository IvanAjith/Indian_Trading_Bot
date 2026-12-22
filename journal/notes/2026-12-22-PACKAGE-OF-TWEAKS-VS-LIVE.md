# Package of tweaks vs the live model - replay of all 19 sessions (26 Nov - 22 Dec 2026)
Replay = what the CURRENT live rules (score 70, day-move gate 0.5%, strict NIFTY gate, dead zone 0.2%, no alerts after 14:45) would have alerted on all 19 days, then the package on top. Not capital-constrained; before charges unless stated. Plan A = full plan, Plan B = 1 lot sold at T1. Return % = profit / money invested.
| Variant | Alerts | T1 | Plan A | A % | Plan B | B % |
|---|---|---|---|---|---|---|
| Live now | 90 | 50% | +16,702 | 0.7% | +14,884 | 1.2% |
| + early_threshold_65 | 99 | 51% | +20,346 | 0.7% | +22,901 | 1.7% |
| + quality_vol_08 | 74 | 54% | +25,471 | 1.2% | +25,061 | 2.5% |
| + stale volume block (>10x) | 73 | 54% | +31,045 | 1.5% | +27,848 | 2.8% |
| + no alerts from 13:00 (= package_22dec) | 56 | 60% | +42,049 | 2.7% | +27,996 | 3.8% |
| + no chase NIFTY beyond 1.0% (not included) | 52 | 61% | +35,162 | 2.4% | +22,931 | 3.3% |
Package: win rate 56% -> 66% (A), max drawdown A -55,134 -> -30,993, Plan B after estimated charges +8,321 -> +23,916 (charges 6,563 -> 4,080, 34 fewer alerts).
Split by period (Plan A, same rules): 26 Nov-10 Dec live +56,735 (35 alerts) vs package +35,574 (26) = WORSE by 21,161; 11-18 Dec live -23,989 (32) vs package -9,135 (17) = better by 14,854; 21-22 Dec live -16,044 (23) vs package +15,609 (13) = better by 31,653.
What the package drops: 45 alerts = 19 winners (+50,533) and 26 losers (-93,693); adds 11 (6 winners +13,475, 5 losers -31,289; mostly early-65 morning entries).
Each tweak on its own: early65 since 16 Dec +16,140 vs live -32,265; quality_vol_08 -1,445; after 13:00 -23,881; stale vol -26,690. no_chase 1.0 not included (lowers the all-days total 42,049 -> 35,162; only the last 3 weeks gain).
Caveats: (1) thresholds were chosen after seeing the days (early65 11 Dec, volume filter 18 Dec, 13:00 cutoff from the user's 10 Dec observation); true out-of-sample is 21-22 Dec only (13 alerts). (2) The package would have cost 21k in the first two weeks. (3) 13:00 cutoff removes late winners (PATANJALI 12:51 fine; JIOFIN 12:59 fine; but afternoon winners like FORCEMOT CE are calls blocked anyway). (4) bearish regime: the vol filter's helper candidate quality_vol_no_short_buildup fails on bearish days and is NOT included. (5) Replay ignores capital limits (Plan B on 50k could not take every alert).
Lab candidate: package_22dec (replay only, nightly). Helper: package_replay_helper_2026-12-22.py.
