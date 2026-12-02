# 2 Dec 2026 - the bot started at 09:26 instead of 09:15 (found from the run log)

Timeline (IST): GitHub fired a stale SCHEDULED run (#23) at 03:28 IST (the 09:15 slot of the day before, delivered ~18 hours late). The guard only checked 'before session end', so it let the run start; the bot idled all night ('market closed, idling') and held the only session slot until GitHub's 6-hour cap at 09:26 IST. The 09:15 timer's run (#26) waited in the queue and was cancelled when the 09:25 run (#27) queued; #27 only started at 09:26:25. Result: bot started 11 minutes late.
Then the first scan took 15.1 min (preload 8.7 min because of Angel One rate limits + 6.4 min scan; yesterday the scan part was 3.0 min). The new extra-tier history loader started right after the core preload and competed for the candle rate limit (4 core symbols failed with 'exceeding access rate' in the first scan). Steady scans were fine (37-52 s).
Cost: first scan finished at 09:42 instead of ~09:26. No known missed call (APLAPOLLO was blocked by the against-the-day gate at 09:42 anyway) but anything between 09:15 and 09:42 was not seen.
Fixes built 2 Dec evening: (1) bot.yml too-early guard: no run starts before SESSION_START (09:00 IST); (2) the extra-tier history loader starts after the first scan.
Watch tomorrow: Actions tab should show the bot starting at ~09:15 and the first-scan message near 09:26-09:30.
