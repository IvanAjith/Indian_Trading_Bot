# Pattern ledger (running; updated in every daily report and every weekly meeting)

Win = reached Target 1. Data: 188 trades, 26 Nov - 7 Dec 2026 (55 reached T1 = 29%). Alerted 17/58 = 29%, silent 38/130 = 29% (all trades, no gate applied). Status: REPLICATED (holds on a new day/sample), SINGLE-DAY (one cluster, do not trust yet), NO EDGE, CONTRADICTED.

| Pattern | Evidence (T1 rate) | Status | What it means for the meeting |
|---|---|---|---|
| Morning vs afternoon entry | before 12:00 41% (39/95) vs after 12:00 17% (16/93); 12:xx 22%, 13:xx 14%; 7 Dec alerts am +12.8k, pm -3.3k | REPLICATED (week 1 and 7 Dec) | shadow time tilt / morning-only candidate; strongest candidate for next live change |
| Trade WITH NIFTY | agree 36% (A +70k), against 18% (A -165k) | REPLICATED (basis of live gate) | live since 7 Dec; check blocked trades vs real result |
| NIFTY x time | agree+am 50%, agree+pm 24%, against+am 26%, against+pm 10% | week 1 only (7 Dec flat NIFTY, gate noise) | the two effects add up; best group "with NIFTY before noon" |
| Gate on a flat NIFTY | 7 Dec: sign flipped at -0.01/-0.03 and blocked 10 signals | NEW problem | candidate: flat zone around 0 |
| Sector agrees with trade | 7/18 = 39%; agree + strength >=2%: 6/10 = 60% (A +37.8k) vs <1%: 1/6; sector agrees but NIFTY against: 0/4 | SINGLE-DAY (all from 7 Dec IT rally) | keep logging; need more days before any rule |
| Silent early winners vs later alerts | 7 Dec: 4 silent IT calls 09:49 +19.6k vs the same 4 as alerts 100 min later +5.3k | SINGLE-DAY | question: why does the score take ~100 min to reach 70 on a strong sector day? |
| Puts on a bullish day / calls on a bearish day | 7 Dec CE 9/17, PE 0/5; 2 Dec PE 6/13; day direction matters more than option side overall (CE 30%, PE 28%) | partly replicated | gate approximates it; flat days are the weak spot |
| Cheap contracts (<Rs 10k per lot) | 7/15 = 47% vs 29% (10-20k) and 22% (20k+) | small sample | watch; may just reflect low-priced stocks |
| OI | flat 44% (7/16), long build-up 31%, short build-up 22% | weak, small | build-up gives no edge; do not trust |
| Score band | 60-64 35%, 65-69 21%, 70-74 29%, 75+ 25% | NO EDGE | the alert score of 70 does not separate winners; alerted T1 = silent T1 = 29% before the gate |
| RSI, volume ratio, stock's own move | no consistent separation | NO EDGE | do not add score boosts for them |
| Losers (stopped before T1, 47 trades) | spread over every hour and both sides; no shared time or side | NO EDGE | stops are not a time/side problem; they track day direction and NIFTY |

## How this feeds the weekly meeting
1. Rank: REPLICATED patterns are candidates for the one live change; SINGLE-DAY patterns stay in shadow until a second day/week confirms.
2. Combine only what has been replayed together (time tilt only helped together with the NIFTY gate).
3. Each pattern carries its money effect (Plan A/B per trade, week, month) from the lab replay, flagged in-sample or out-of-sample.

## Update 8 Dec 2026 (222 trades)
- Morning vs afternoon: before 12:00 46% (54/118), after 12:00 18% (19/104) overall; alerted before 12:00 59% (A +24k) vs after 12:00 20% (A -24k). Still holds in aggregate.
- Time tilt window (+5 for 10:00-11:59): CONTRADICTED on 8 Dec (-1,026 vs live +15,541). On 7-8 Dec the strong window is 09:15-10:20 (16/19 T1), the weak one 10:20-12:00 (6/21).
- Early-window silent calls: 7-8 Dec 85% T1 (11/13 with NIFTY agreeing); week 1 only 45% (9/20) - TRENDING-DAY DEPENDENT, not a rule yet.
- Alert timing: silent early calls beat later alerts on both 7 and 8 Dec - REPLICATED; the score takes until 10:25+ to reach 70.
- Sector agrees: REVERSED on 8 Dec (against 8/9 T1, agree 7/22) - no consistent effect; downgrade to NO EDGE unless it reappears.
- NIFTY gate scoreboard (out-of-sample, 7-8 Dec): blocked real winners +8,272 (ADANIPOWER PE), saved ~0; flat-zone evidence strengthened.
- Expiry-day NIFTY options: premium moves are real but extremely fast and noisy; 8 Dec both NIFTY alerts +6,646 on paper, not followable live.

## Update 9 Dec 2026 (256 trades)
- Early window vs rest: alerts before 11:00 3/4 T1 (A +5.6k); 11:00 onward 0/8 (A -19.2k). Third day running - REPLICATED; late-call cutoff candidates (13:00/14:00) now in the lab.
- Sector: IT won early, IT also lost late (TCS 12:59, HCLTECH 14:39) - time dominates sector; stays NO EDGE.
- Puts on a mildly up NIFTY day: PIIND, ADANIGREEN, ADANIPOWER all failed (0/3 alerted) - consistent with "put against day direction" losing.
- Score 75+: KPITTECH win, ADANIPOWER and HCLTECH losses - no score edge.
- Early caution (replay only, -8%): would have cut winners that dipped first (KPITTECH, ETERNAL, TATAELXSI) - one day, in-sample.

## Update 10 Dec 2026 (287 trades)
- Alert timing (silent earlier vs alert later): 10 Dec JSWENERGY 10:49 vs 11:29, VMM 11:20 vs 12:51, SUPREMEIND 12:55 vs 14:06 - silent reached T1, alerts did not. Now 4 days in a row (7, 8, 9? partly, 10 Dec) - REPLICATED.
- NIFTY-down day: all 5 alerts were puts, 0 T1; 4 of 5 silent T1 winners were puts - direction right, timing late.
- SAIL PE score 86 at 09:36 stopped out: a score does not guarantee follow-through (no score edge).
- Index triggers (out-of-sample, written before 10 Dec): NIFTY bearish vwap_flip 10:18, range_break 10:29, prev_level_break 12:50 all had 0.37-0.6% favourable spot move by the close (proxy T1). BANKNIFTY mixed. Tracker not yet live.

## Update 11 Dec 2026 (326 trades; week 7-11 Dec = 42 alerts)
- Time: before 11:00 11 of 14 alerts reached T1 (A +36.9k); 11:00-13:00 4 of 18 (A -15.0k); after 13:00 4 of 10. REPLICATED (early window), mid-day weakest.
- Side: week calls 17 of 30 T1, puts 2 of 12 (both 11 Dec) - single-week.
- Silent earlier vs alert later: 25 pairs, avg gap 74 min, 17 vs 10 reached T1 - SELECTION-BIASED; lowering the score to 65 before 11:00 replays worse (A +10.3k vs +22.1k).
- Index triggers 11 Dec (NIFTY only, others over budget): whipsaw day, net A -1,069 / B -1,098; call range_break +9,243.
- Caution readings: 3 of 3 matched outcomes (confirming -> stop, mixed -> loss, bleed -> T1) - tiny n.
- Giveback: VMM peak +6.6% < 8% so no fire.

## Update 14 Dec 2026 (10 alerts, 2 T1, A -33,436)
- NIFTY near flat (within 0.1%): now 18 alerts, 4 T1, A -38,448 (was 12 / 3 / -17,617). 0.1-0.2%: 10 alerts, 3 T1, A -7,024. STRENGTHENED (candidate: nifty_dead_zone_0_1 / _0_2); proposed mid-session 14 Dec.
- Early window (before 11:00): 25 alerts, 16 T1 (64%); today 7 alerts, 2 T1. WEAKENED but still positive; depends on NIFTY not being flat.
- Closed-trade loss note fired at 10:18/10:24 with 5 hours left; day kept falling (A -33,436 vs -4,615 if stopped). "Wait if time remains" NOT supported.
- Bearish index range_break: NIFTY, BANKNIFTY, FINNIFTY all T1 (3 of 3, 14 Dec); bullish FINNIFTY 0 of 3. Single day.
- Sector: no edge (two same-sector stocks both stopped).

## Update 15 Dec 2026 (16 alerts, 3 T1, A -38,705)
- Whipsaw days (NIFTY already both +0.1% and -0.1% vs yesterday's close before the entry): 48 alerts, 12 T1, A -80,892, B -41,474; calm days: 38 alerts, 19 T1, A +52,143. Exploratory, found after seeing 14-15 Dec; candidates no_chop_day_0_1, dead_zone_0_2_no_chop.
- NIFTY within 0.1% of flat: 28 alerts, 6 T1, A -59,564 (REPLICATED in two new days). 0.2%+ away: better but not safe (BANDHANBNK, HDFCLIFE stopped).
- Closed-trade loss note: fired 11:28 with ~4 hours left, day fell further (A -38,705 vs -16,770). "Wait if time remains" NOT supported (second day).
- Score trail: median 47 min from first 65 to 70, 67 min from first 60 to 70 (19 stocks). Outcome test pending.
- Early window (before 11:00): 3 alerts, 1 T1 today; now 28 alerts, 17 T1 - weakening.

## 16 Dec 2026
- Silent twin hit T1, later alert for same stock stopped out: 3 of 4 morning stop-outs (UJJIVANSFB, PATANJALI, BANDHANBNK). Alert fires after the move; earlier silent entry caught it. NEW, test no-chase/earlier-trigger.
- Dead zone untested so far: no alerts inside +/-0.2% on 16 Dec (clear bearish day).
- Blocked calls vs falling NIFTY won on 16 Dec (+9.3k A) but override-by-stock-strength loses over all days: do not promote.

## 17 Dec 2026
- Silent twin first, alert later stopped out: SUPREMEIND PE (silent 10:37 +4,414; alert 11:36 -4,988). Now 4 cases in 2 days.
- Blocked calls vs falling NIFTY won again; whole-sample still negative. Not promoted.
- Cheap options (premium ~13) swing 10-20% a minute with the stock flat; quote noise can trigger stops.
- Dead zone = strict gate on both new days (no alert differed).

## 18 Dec 2026
- Bullish trend day: 8 of 11 alerts reached T1; silent total +76,719 vs alerts +15,671.
- Silent-twin-then-alert: BIOCON and LUPIN worse as alerts; 6 others equal/better. Pattern mixed.
- Protect note at 11:27 would have banked +8,719 A vs +15,671 final (gave up ~7k).
- Dead zone identical to strict gate on 16, 17, 18 Dec.

## 18 Dec 2026 - full-sample patterns (see 2026-12-18-PATTERNS-QUALITY-FILTER.md)
- Put alerts weak in both halves (T1 21-22%); calls with NIFTY >= +0.2% strong (60-67%); volume < 0.8 weak (24%); silent winners are morning entries (58% vs 30% before 11:00).
- Quality filter (volume>=0.8, before 13:00, calls or strong-NIFTY puts): replay 30 alerts, T1 67%, 6.2% return; shadow only.

## 21 Dec 2026 (bearish day)
- Replicated: morning alerts/silent winners (<11:00); alert-after-the-move loses (SHREECEM, MAHABANK).
- Contradicted: short-buildup puts weak (5 of 8 reached T1 on a bearish day) - regime dependent; quality_vol_no_short_buildup fails (deletes all puts).
- New: stale volume (ADANIENT 32.6x, flat OI) as a bad score input.

## 22 Dec 2026 (bearish, bounce after -1.19%)
- Replicated: morning entries (<11:00 2/2 T1); alert-after-the-move loses (ADANIENSOL, KARURVYSYA).
- Contradicted (again): short-buildup puts fine on bearish days.
- New single-day: 4 alerted puts at NIFTY <= -1.0% all stopped (bounce).
- New 8-session: index triggers 63 trades T1 57% A +128k B +39k, concentrated in trend days; NIFTY-only 22 trades A +24k.

## 23 Dec 2026 (flat NIFTY, -0.55% to +0.17%)
- Contradicted: morning entries better (before 11:00 5 of 14 T1, from 12:00 10 of 29; both weak).
- Replicated: alert at the score threshold with a losing silent twin earlier (BLUESTARCO). Index triggers fail on flat days (2 of 10 T1).
- New single-day: gates blocked 5 calls at score 70+ worth +6,944 silent; data glitch BOSCHLTD -94% day change (score 75-86, over budget).
- Process: restarted day overwrote per-day jsonl files (fixed, recovered).

## 24 Dec 2026 (bearish, NIFTY -1.0%)
- Replicated (strong): alert after its own silent twin already won/lost loses (PAYTM +17 min, SHREECEM +47 min); alerts at score 70.0-70.9 stopped 5 of 6; penny premium weak (SAGILITY Rs 0.56).
- Single day: calls on a -1% NIFTY day lose (2 of 10 T1).
- Package shadow day 2: 4 of 4 T1 vs live 2 of 8.

## 28 Dec 2026 (flat day, package day 1)
- Replicated: flat NIFTY days (within +-0.3%) give few or no package alerts; silent winners cluster in low-score (60-68), low-volume, penny-premium contracts that the package gates out.
- Single day: silent T1 rate 11 of 23 (48%) with all gates off; gates removed winners and losers about equally (net silent +787 A).

## 29 Dec 2026 (bearish, NIFTY -0.69%, expiry day)
- Replicated: alerts come after their silent twin has already moved (TATACONSUM +2 h, AMBUJACEM +2.5 h); penny premiums under Rs 5 make most silent winners (19 of 19 gated).
- New hypothesis (in-sample): on NIFTY <= -0.3% days, stock puts with premium >= Rs 5 and score 60-64.9 reached T1 47% (98 trades, A +14,530) vs 37% at 70+ (38 trades, A -40,073). Meeting item.
- Single day: expiry-day contracts spike and reverse inside one minute (TATACONSUM 6.40-8.70 in one 15-minute bar).

## 30 Dec 2026 (NIFTY +0.75% -> -0.76%, first day on the January series)
- New: when NIFTY crosses -0.5% the package releases many correlated put alerts at once (8 in 40 minutes); the -0.5% put rule delayed or blocked 6 puts (NATIONALUM, RVNL, JIOFIN ...) that the old rules would have sent 30-35 minutes earlier.
- Replicated: alerts came after silent twins had moved; contract liquidity is mostly fine (only RVNL thin: 14 lots).
- Data oddity: bad FINNIFTY index-trigger quote (Rs 3,515) spoils the silent footer total.

## 31 Dec 2026 (flat NIFTY, package day 4)
- Replicated: on flat NIFTY days stock puts lose (28 silent puts, 5 reached T1, A -77,123); the NIFTY dead zone blocks them.
- Single day: marginal pass (NIFTY +0.22% vs the 0.2% dead zone) lost -3.5%.

## 1 Jan 2027 (flat NIFTY, package day 5)
- Replicated: flat NIFTY days -> package sends 0-1 alerts; silent stock puts reach T1 16% (4/25); dead zone blocked 1 winner and 3 losers.
- Data: 15-minute candle failures 21% (44/206).
