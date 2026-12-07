# 7 Dec 2026 daily report (first day of release 2026-12-07-nifty-gate)

## 1. Result
8 alerts, 5 wins, 3 reached T1. Plan A +Rs 9,495.50 (+3.3% on 283,574), Plan B +Rs 2,998.76 (about +2,353 after estimated charges of Rs 645); Plan A charges about Rs 989. Peak capital A 243,680 / B 121,840.
TATAELXSI CE 09:52 T1+T2 +8,156 | HCLTECH CE 11:32 T1 then square-off +5,456 | WIPRO CE 11:35 -1,080 | TCS CE 11:36 +284 | JUBLFOOD PE 12:18 stop -5,075 | INFY CE 12:28 +688 | SYRMA CE 13:50 -3,627 | PERSISTENT CE 14:04 T1 +4,694.
Plan B on Rs 50,000 with real timing: takes only 5 of 8 (TCS, INFY, PERSISTENT skipped for cash because HCLTECH/WIPRO/JUBLFOOD/SYRMA were held to square-off), result about -Rs 20. On Rs 1 lakh: all 8, +2,999.
Day limit: Plan A crossed +5,000 at about 10:03 (TATAELXSI T2) - one "DAILY LIMIT REACHED" note was due; ask Ajith whether it arrived once.

## 2. Silent calls that reached a target
Silent 14 trades: 9 profit, A +19,341, B +6,015, 6 reached T1. IT calls at 09:49-09:52 (score 61-64) with IT sector +3.1-3.8% and 100% of IT peers up: HCLTECH +7,684 (T1,T2), TCS +6,674 (T1), WIPRO +4,620 (T1), INFY +648; CIPLA T1,T2 +5,924; GAIL T1,T2 +7,774; LICHSGFIN T1 +5,480 (13:58). Why silent: score 61-64 < 70 early; the 70 line was reached only at 11:32-11:36 (volume/OI part built through the morning).

## 3. Losers / square-offs
Puts all lost: 5 PE trades, 0 reached T1, -20,362 (KEI SL -8,390, JUBLFOOD alert SL -5,075 and silent SL -6,275, SUZLON -2,286, INOXWIND small +). Calls: 17 trades, 9 T1, +49,198. NIFTY CE silent 09:27 stopped (-5,312). SYRMA alert 13:50 -3,627 (afternoon, tilt -5). WIPRO/TCS/INFY alerts squared off flat/small after entering late.

## 4. Alert-timing check - YES, strong case
The silent IT calls at 09:49 beat the alerts on the same stocks 1h40m later: HCLTECH silent +7,684 vs alert +5,456; TCS +6,674 vs +284; WIPRO +4,620 vs -1,080; INFY +648 vs +688. Four silent: +19,626; four alerts: +5,348. The score took ~100 minutes to reach 70 on a day when the whole IT sector was +3-4.7% from the open. Sector reference had it at 09:49 (IT +3.8%, 10 of 10 peers up). Heads-ups at 65-66 for INFY/WIPRO/TCS/HCLTECH came at 10:00-10:42.

## 5. Missed calls
None reported. Over budget (12): TATAELXSI (125 lots, alert still taken at a cheaper size), WIPRO, SYRMA, LTM, DRREDDY, PERSISTENT, RBLBANK, ACUTAAS, BANKINDIA, LAURUSLABS, COFORGE, BOSCHLTD.

## 6. Bot health and first-day checks of the 7 Dec release
- Scans 275, 201 symbols, first scan 2.6 min, average 59s, slowest 158s; 15-min data 191 ok / 17 failed (8%); rate-limit retries 539; no errors; data checks clean 188/188.
- Release stamp present on all 22 rows. Sector fields real on real symbols (IT 9-11 peers, banks 20, FINANCE 14, CHEMICALS 3 peers), index rows None as designed. spot_path and est_charges present. No index_regime silent trade opened (regime readings still logged).
- blocked-2026-12-07.jsonl: 11 lines (nifty_strict 10, against_day_move 1). BUT zero silent trades carry blocked_by: (a) the gate check runs BEFORE the one-alert-per-day check, so HCLTECH, TCS, TATAELXSI, PERSISTENT (already alerted/alerting) were logged as blocked; (b) over-budget ones (LTM, DRREDDY, RBLBANK, COFORGE, BANKINDIA) never open a silent trade; (c) a symbol already silently tracked is skipped. So the "what the gates blocked" table is empty and the blocked count overstates the effect.
- NIFTY gate on a flat day: NIFTY moved -0.01 to -0.03 around 10:18 and 12:19-12:21, so the strict sign blocked 10 signals on tiny noise (-0.01 to -0.03). Real effect today: JUBLFOOD PE blocked at 11:17 (NIFTY +0.32) but alerted at 12:18 (NIFTY -0.03) and lost -5,075; PERSISTENT delayed from 12:21 to 14:04 (won). Net effect on today's alerts about nil.

## 7. Recommendations
- Bug/logging fix (on approval): in _log_blocked add already_alerted, over_budget and already_silent flags and log once per symbol; and in the review count only blocks that would otherwise have alerted. No rule change.
- Rule changes for the 11 Dec meeting (lab-test, one live change): (1) a flat zone for the NIFTY gate (e.g. ignore NIFTY within +/-0.1%) - today's evidence: the sign flipped on -0.03; (2) a sector-strength path so a stock with the whole sector strongly with it can qualify earlier than score 70 (sector is logged only today; 4 silent IT calls = +19.6k); (3) time tilt shadow: morning_only_before_12 +3,320 vs live today (4 alerts am +12,816, 4 pm -3,320).
- Do not change anything live before 11 Dec.

## 8. Agenda additions for 11 Dec
Flat zone for NIFTY gate; sector-led early entry; puts on a bullish day (0 of 5 reached T1); capital tied up by square-off holds in Plan B on Rs 50,000 (5 of 8 taken, about 0); IT-day case (alerts 100 min after silent winners); blocked-log fix result; whether the daily limit note arrived once.
