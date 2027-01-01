# NIFTY learning plan (set 31 Dec 2026, user: keep learning; one NIFTY call a day is fine but it must be almost always positive)

## Goal and an honest bar
- Goal: at most one NIFTY call a day, picked only when conditions are strong, with a high T1 rate and a positive Plan B week. The user's aim is 80-90%.
- Break-even bar with costs is about 62% T1 (stop -18%, T1 +15%); the stock package gets about 73%. NIFTY candidates so far: best groups 60-70% on 10-20 trades (picked from many tried, so optimistic). 80-90% would need a real edge that no signal has shown yet; we find out with data, not by lowering the bar.
- Promotion test (proposed): at least 40 candidate calls in live-shadow, T1 >= 65% (stretch 75%), Plan B after charges positive in both halves and in at least 3 of 4 weeks, alert score/volume checks the same as stock alerts. Until then nothing alerts.

## Data now being collected (from the next session, needs the merge)
nifty-tape-<date>.jsonl, one row per scan (~100 s): NIFTY spot and day change, ATM and 2 strikes each side of the nearest expiry (CE/PE price, IV, volume, OI, OI change), put/call OI ratio, call/put OI walls, share of F&O stocks up / average move / +-1% counts, heavyweights' moves (RELIANCE, HDFCBANK, ICICIBANK, INFY, TCS, BHARTIARTL, ITC, SBIN, LT, AXISBANK, KOTAKBANK, HINDUNILVR), BANKNIFTY / FINNIFTY change. This replaces the option-price model with REAL option prices and adds new candidate inputs: IV level and change, OI walls and PCR shifts, breadth, heavyweight divergence.
Still missing and would help (needs your OK, extra API calls): India VIX, 1-minute NIFTY spot, quotes for the next-week expiry, BANKNIFTY option quotes.

## Candidates under test (nifty_lab/scoreboard.py, run each day, first signal per day)
prev_level_break, vwap_flip, range_break (existing silent triggers); new: gap_fade, compress_break, failed_break (trap reversal), vwap_hold, trend_pm (afternoon trend day), exhaustion_fade. Model-based first run (23 days): range_break 11:30-13:30 skipping Mon/Tue: 11 calls, 64% T1, +Rs 5,741; vwap_flip 09:45-14:00 skipping Mon/Tue: 10 calls, 70%, +Rs 6,638; trend_pm: 8-13 calls, 62%; vwap_hold 11:30-13:30 skipping Mon/Tue: 8 calls, 62%; compress_break and prev_level_break lose. All small samples, picked from many; treat as leads.
Planned once tape data exists (about 10 sessions): OI-wall proximity, PCR shift, IV expansion, breadth divergence from NIFTY, heavyweight lead/lag, and a 'one best moment per day' selector that waits for 2 candidates to agree.

## Update 1 Jan 2027
Tape works (292 rows). Broker IV is 0, so IV is computed offline from option prices (nifty_lab/iv.py): 1 Jan ATM IV fell 11.7% -> 9.7% through the day. New hypothesis to test as tape days accumulate: on flat/neutral days IV bleed makes long NIFTY options lose beyond time decay, so a NIFTY call needs a volatility-expansion or trend-day condition first.
