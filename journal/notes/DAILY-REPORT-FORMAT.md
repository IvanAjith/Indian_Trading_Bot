# Daily end-of-day report (agreed 1 Dec 2026)

Give this to Ajith after every session (after he pastes the end-of-day summary and nightly note), in plain words:
1. Result of the day and each alert in one line (what happened).
2. Silent calls that reached a target: how it moved, why it worked, what was learned, why it stayed silent.
3. Calls (alerted and silent) that lost or were squared off: why, with the cause.
4. Alert-timing check: did a silent call win first and the alert came after the move?
5. Missed calls (advisor/friend): cause, verified from the universe file, over-budget list and journal.
6. Bot health (15-minute data, scan time, retries, errors).
7. Recommendations, each labelled: bug/coverage fix (can be built on approval) or rule change (lab-test, decided at the weekly meeting, one per week).
8. Running agenda for the weekly meeting.
9. Patterns learned (added 7 Dec): what winning trades, losing trades, silent winners and silent losers shared today, checked against the running PATTERN-LEDGER.md (new / replicated / single-day / contradicted), and how it helps the weekly meeting. Update the ledger each day.
No code or rule changes during or right after a session without his approval. Save the day's analysis as a note on the journal-data branch (journal/notes/).
10. (added 22 Dec) PACKAGE SHADOW COMPARISON until the package decision: run opt_22dec/package_day.py <journal_dir> <date> and show, for the day: the alerts package_final_22dec would have sent (time, trade, score, reached T1?, exit, Plan A, Plan B), the live-rules replay, what the package skipped (winners vs losers) and what it added, the actual alerts, and update PACKAGE-SHADOW-TRACKER.md (running table + verdict against the criterion). Live rules stay unchanged meanwhile.
