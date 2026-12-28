# Daily report - Mon 28 Dec 2026 (package day 1, release 2026-12-28-package)

**1. Result:** 0 alerts, 0 heads-ups, Plan A / Plan B Rs 0. Quiet flat day (NIFTY -0.34% at 09:31, back above +0.3% by midday). CORRECTION (28 Dec, later): the old rules would NOT have sent 0 alerts - YESBANK CE re-scored 82.8 at 10:48 with NIFTY +0.21% (above the old 0.2% dead zone), cost Rs 8,086 a lot (about Rs 0.26 a share), and only the Rs 5 premium floor stopped it. The replay missed it because the journal keeps one row per symbol per day and YESBANK's first (silent) row was at 09:33 with score 68. Its outcome is unknown (not recorded). From the next session a silent 'twin' row is logged for such blocks.

**Package check (session 1 of 10):** live 0 alerts, replay of the old rules 0 alerts - nothing to compare yet. Plan A/B totals since go-live: Rs 0 / Rs 0. All history unchanged: A -126,835, B -67,455.

**2. Silent winners (11 of 23 silent paper trades reached T1; silent A +787, B +302 before charges):** YESBANK CE 09:33 +6,842 (1.8x volume but Rs 0.45 premium, dead zone), SRF PE +1,860, ADANIENSOL PE +2,079, SUZLON PE +3,302 (Rs 0.63), SBICARD PE +1,184, BIOCON CE +3,050, ATHERENERG CE +1,316, CANBK PE +810, JUBLFOOD PE +1,262, GODFRYPHLP PE +781, PHOENIXLTD CE +920. None of them would pass the package: scores 60-68 (below 65/70), volume under 0.8x on most, premiums under Rs 5, or NIFTY inside the dead zone.

**3. Silent losers (12):** NIFTY PE 09:34 -2,882 (score 62, 4 minutes), POLYCAB, SHREECEM, PGEL, ASTRAL, DATAPATTNS -4,272, SONACOMS, NAUKRI, SAIL and others - all score 60-66, 8 of 12 on volume under 0.8x or inside the NIFTY dead zone. The gates kept all 12 out; they also kept all 11 winners out, so today the filter was neutral (net silent result about zero).

**4. Alert-timing check:** no alerts, nothing to time.

**5. Missed calls:** four signals reached the alert score but were blocked by a gate (blocked-2026-12-28.jsonl): YESBANK CE 82.8 at 10:48 (premium Rs 0.45, below the Rs 5 floor), AMBUJACEM PE 70.0 at 13:15 (against the day's move), SBICARD PE 74.6 and NAUKRI PE 70.0 at 13:30 (NIFTY +0.06%, inside the 0.2% dead zone). Their silent twins: YESBANK and SBICARD won, NAUKRI lost, AMBUJACEM lost. So 2 of 4 would have won.

**6. Bot health:** 280 scans, 192 symbols each, first scan 5.5 min, average 57 s (slowest 167 s); API calls 9,050; rate-limit retries 644; 15-minute data 171 ok / 29 failed (14.5% failed - watch it; a high failure share can hide signals). 0 data-check issues (791 rows clean).

**7. Recommendations:** none to build. The bot did what the package says. Watch: (a) 29 failed 15-minute fetches and 644 retries - if the share stays above 10% for 3 sessions, raise as a coverage fix; (b) the volume floor 0.8x removed most early-day silent winners today (SRF 0.18x, a T1 winner) - note it for the meeting, do not change a rule on one day.

**8. Agenda for the next weekly meeting:** NIFTY alerts (trigger, side rule); package 10-session check (session 1: no data); +-25% day-change guard (open); whether the 0.8x volume floor and the Rs 5 premium floor cost winners (today: 11 silent T1 winners, all gated out).

**9. Patterns (PATTERN-LEDGER):** replicated - flat days with NIFTY inside +-0.3% give few alerts (3 of 12 flat days now had no package alert); silent winners cluster in low-score (60-68) penny-premium contracts; single day - silent T1 rate 48% even with the gates off, close to the all-history silent rate.

**NIFTY watch (decision 24 Dec: observe, no change):** regime readings NIFTY 2 bearish / 43 neutral / 4 bullish, first bearish 09:31, first bullish 11:01. Silent NIFTY triggers: range_break CE 10:44 T1 (+Rs 1,168 Plan B), prev_level_break PE 10:07 loss (-838), vwap_flip CE 11:01 loss (-1,643), range_break PE 12:17 loss (-1,048): 1 of 4 reached T1. BANKNIFTY/FINNIFTY (data only): 13 index-trigger trades in all, 6 reached T1.
