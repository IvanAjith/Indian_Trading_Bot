# Patterns in winners / losers (alerted and silent) and a quality filter - 26 Nov-18 Dec 2026 (17 days, 521 stock trades score>=60)
Alerted (133): T1 32%, avg Plan A return -2.4%. Silent (388): T1 34%, -1.7%.
ALERTED patterns (consistent in both halves unless noted):
- Calls with NIFTY >= +0.2%: T1 60-67%, return +4.7..+4.9% (n=37). Calls with NIFTY < +0.2%: T1 20%, -4.1% (n=45). (the live dead zone already enforces this for calls)
- Puts: T1 21-22% in BOTH halves (-3.9% / -7.1% return), 47 of 48 short-buildup alerts are puts (T1 21% vs calls with long buildup 39%). Puts T1 25% even when NIFTY <= -0.5 (n=12). Sample is a bullish-ish period, so regime dependent.
- Volume ratio < 0.8: T1 24% (29% / 23% halves), return -6.3%.
- Entry time: 10-11 best (50%), 12-13 23%, 13-14 18%, 14+ 22%.
- Premium < 5: T1 21%, return -9.2% (second half only); premium 5-15 best (42%).
SILENT (388): winners vs losers - entered before 11:00 58% vs 30%; entered after 13:00 16% vs 39%; dte >= 15 15% vs 26% (near expiry better). No separation by volume, put/call, stock move >= 2.5%, premium < 5. Silent T1 by time: <10 48%, 10-11 51%, 12-14 27-28%, 14+ 8%.
Quality filter replay on the live (stage 3) alerts (A / B / alerts / T1 / return on invested; 26Nov-8Dec A | 9-18Dec A | 16-18Dec A):
- live: 67 alerts, T1 49%, +32,746 / +21,627, 1.6% | +50,169 | -17,423 | -16,221 (21)
- volume>=0.8 & not short_buildup: 36 alerts, T1 64%, +66,220 / +34,731, 5.6% | +48,604 (20) | +17,616 (16) | +11,186 (9)
- volume>=0.8 & before 13:00 & (call or put with NIFTY<=-0.5): 30 alerts, T1 67%, +59,249 / +28,873, 6.2% | +48,077 (17) | +11,172 (13) | +6,746 (10)
- volume>=0.8 & before 13:00 & not short_buildup: 26 alerts, T1 69%, +63,718 / +28,617, 7.5% | +47,757 (16) | +15,961 (10) | +11,535 (7)
Out-of-sample style check (features visible in the first half, tested on the second half): passes filter 50% T1 / +1.4% vs fails 24% / -6.6% in 9-18 Dec; first half 29% vs 22%.
Caveats: the thresholds were chosen after seeing all 17 days; the second half was call-friendly (alerted calls T1 48% vs 28% in the first half); puts may work in a real bear trend (only 12 alerted puts at NIFTY <= -0.5). Charges saved ~Rs 140 per skipped Plan A alert (about Rs 4-6k over 17 days), small next to the P&L effect.
Built: 3 replay-only lab candidates (quality_vol_08, quality_vol_no_short_buildup, quality_vol_morning_calls_or_strong_put) so new days are the test. No live change (18 Dec meeting decision: keep live rules this week). Helpers: pattern_buckets_helper_2026-12-18.py, quality_filter_replay_helper_2026-12-18.py.
