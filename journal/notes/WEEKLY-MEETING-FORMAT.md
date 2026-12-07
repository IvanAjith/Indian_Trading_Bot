# Weekly meeting format (standing, set 2026-12-04) - agenda: higher-QUALITY calls

Every Friday meeting follows this order. Look back over the last 2 weeks (rolling), remember ALL earlier discussion, and flag each number as in-sample (rule chosen after seeing the data) or out-of-sample (new trades after the release).

1. **What we learned in the past 2 weeks** - results by release (change_review table), what each live gate blocked and whether the blocked trades would have won, sector reference, daily-limit messages, real-money checklist (n of 4 measured).
2. **Winners vs losers (alerted trades)** - patterns in time of day, NIFTY direction, stock move, score parts, side, cost, OI, day type; what does NOT separate them.
3. **Silent winners vs silent losers** - same angles on trades below the alert score (T1 reached vs not); anything shared that no score captures.
3b. **Pattern ledger review** - walk PATTERN-LEDGER.md: which patterns are replicated, single-day, no edge or contradicted, and which are candidates for the one live change.
4. **Recommendations** - each with evidence, sample size, trade-off, and a "do nothing" alternative.
5. **Earlier discussions: which points are still valid now** - carry-forward table of every past decision, shadow run, candidate, "not to do" item and open question, marked: still valid / now supported / now contradicted / needs more data.
6. **Combinations that can go live next session** - lab replay of single rules and of combinations (they interact: e.g. the time tilt only helped with the NIFTY gate), out-of-sample first; fewer alerts means less learning data, so show alert count too.
7. **Money if we apply them** - Plan A and Plan B, per week, per trade, per losing trade, per month (about 21 trading days), after estimated charges, and Plan B capital-constrained on Rs 50,000 with real timing. Always state the week-to-week range, not just the average.
8. **Decisions needed + trade-offs**, then: live changes this week, shadow runs, data-only items, merge in ONE shot before the next session.

Standing rules: live rules only change at the meeting with explicit OK; paper only; anything not promoted runs in shadow with a before/after log; daily 8-part report after each end-of-day paste (DAILY-REPORT-FORMAT.md); keep a dated decisions note per meeting (see 2026-12-04-DECISIONS-AND-FOLLOW-UP-11-DEC.md); "not to do" list stays until the data contradicts it.
