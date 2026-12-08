# 8 Dec 2026 daily report (release 2026-12-07-nifty-gate, day 2)

## 1. Result
9 alerts, 7 wins, 7 reached T1. Plan A +Rs 18,601.60 (+6.8% on 273,803), Plan B +Rs 11,252.39 (+8.5%); estimated charges Plan B Rs 686 (net about +10,566), Plan A Rs 1,172. 2 losses: BHARATFORG -7,080 (score 81, stopped 8 min after entry), FORTIS -558 (square-off).
NIFTY 26100 CE 10:25 +3,585 | HCLTECH +2,188 | INFY +1,696 | SRF T1,T2 +7,636 | NIFTY 26050 CE 10:59 +3,061 | BHARATFORG -7,080 | FORTIS -558 | BIOCON +2,250 | FORCEMOT +5,824.
Plan B cumulative: crossed +5,000 at 11:10 (NIFTY 26050 booked) -> a Plan B limit note was due at about 11:10; Plan A (realized +3,585 at 10:29, SRF T1 about 10:52) crossed +5,000 about 10:50. Ask Ajith to confirm TWO notes, once each, at roughly those times.
Plan B on Rs 50,000 with real timing (T1 releases cash): all 9 taken, +11,252.

## 2. Silent calls that reached a target
25 silent: 11-12 profit; A +1,849. The early ones (09:40-10:19, scores 60-66) reached T1 in 10 of 10: ADANIPOWER PE 84.2 +8,272 (T1,T2; blocked by the NIFTY gate, NIFTY only +0.12%), GAIL CE +6,177, SRF CE 09:47 +7,438, HINDUNILVR +1,551, INFY 09:58 +6,912, MAZDOCK +1,886, CONCOR PE +4,700, HCLTECH 10:16 +9,020, CROMPTON PE +5,138, NIFTY CE 09:32 +690.

## 3. Losers / square-offs
Silent losers cluster at 10:22-11:23 on CE: VBL -6,860, EICHERMOT -6,280, ASIANPAINT -7,635, CIPLA -6,018, DLF -8,037 (all with NIFTY +0.5% to +0.75%, big day move already), TATAELXSI -2,628. After 12:20 silent calls lost small (BEL, INOXWIND, 360ONE, SUPREMEIND ...); only ADANIENT PE won. Alert losers: BHARATFORG (score 81, auto sector, stopped in 8 min), FORTIS (flat to square-off).

## 4. Alert-timing check - YES (second day running)
Silent early calls beat the later alerts on the same stocks: HCLTECH silent 10:16 +9,020 vs alert 10:40 +2,188; INFY silent 09:58 +6,912 vs alert 10:42 +1,696; SRF silent 09:47 +7,438 vs alert 10:45 +7,636. GAIL, CONCOR, CROMPTON, ADANIPOWER, MAZDOCK won silently and never alerted. Across 7-8 Dec, entries before 10:20: 16/19 reached T1 (84%, A +89,617), 18 of the 19 silent (scores 60-69); entries 10:20-12:00: 6/21 (29%, A -36,511), silent 0/12. BUT on week 1 (26 Nov-4 Dec) the same early-silent group (NIFTY agrees) was 9/20 (45%, A -16,553) - so it is a trending-day effect, not yet a rule.

## 5. Missed calls
None reported. Over budget (10): FORCEMOT (alert still sent), FORTIS (alert sent), MAHABANK, DATAPATTNS, ATHERENERG, BANKINDIA, BHARATFORG (alert sent), BANKNIFTY, FINNIFTY, BOSCHLTD.

## 6. Bot health and checks
231 scans, 188 symbols, first scan 3.7 min, avg 72s (slowest 198s) - slower than 7 Dec (59s); 15-min data 194 ok / 20 failed (9%); rate-limit retries 485; data checks 222/222 clean. Blocked log with new flags: 4 blocks, only 1 would have alerted ... ADANIPOWER carries blocked_by=nifty_strict (the table now works): the gate cost +8,272 today; CROMPTON PE 14:18 (76.1) was blocked too but its silent copy from 10:19 already won +5,138. No index_regime silent trades. Expiry day: NIFTY 08DEC contracts (0 days to expiry): spot 26091 -> 26125 (+34 points) while the 26100 CE went 65.65 -> 87.75, consistent with the spot move (so the print was real), then 79.85 with spot flat at 26124 (expiry-day premium noise) -> exit at the T1 price. Both NIFTY alerts today were expiry-day trades (+3,585, +3,061); not followable in real time.

## 7. Recommendations
- Logging (on approval): add a days-to-expiry tag to every row so expiry-day trades report separately.
- Rule candidates for 11 Dec (lab-test, one live change): (1) flat zone for the NIFTY gate - now 2 days of evidence (7 Dec flips at -0.03, 8 Dec blocked an 84.2 put at NIFTY +0.12 that made +8,272); (2) a narrow early-window rule (09:15-10:20, NIFTY agrees, score 60+): 85% T1 on 7-8 Dec but only 45% on week 1 - lab-test only; note it overlaps the "do not lower the alert threshold" item, so it needs a fresh decision; (3) the time tilt as built (+5 for 10:00-11:59) is CONTRADICTED: on 8 Dec it scores -1,026 vs live +15,541 (it adds DLF -8,037 and EICHERMOT -6,280 and drops BIOCON +2,250); the best window on 7-8 Dec was before 10:20, not 10:00-11:59. Do not promote.
- Nothing live before the meeting.

## 8. Agenda additions
Flat-zone evidence; early-window rule vs trending-day dependence; tilt contradicted; expiry-day handling; alert latency (score reaches 70 only after the early move); gate scoreboard so far (7-8 Dec: blocked real winners +8,272, saved about 0); sector pattern reversed today.

## 9. Patterns learned (see PATTERN-LEDGER.md update 8 Dec)
Winners (7/9 alerts, 18/34 trades): calls on a NIFTY-up trend day, early entries, momentum already underway. Losers: CE entries 10:22-11:23 on stocks already up strongly (VBL, EICHERMOT, ASIANPAINT, DLF, CIPLA), afternoon silent calls, BHARATFORG. Sector contradicted: IT was -1.3% / -0.9% yet INFY and HCLTECH silent calls won T1,T2; sector 'against' reached T1 8 of 9, 'agree' 7 of 22 - the opposite of 7 Dec.
