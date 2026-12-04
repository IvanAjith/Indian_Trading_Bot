# Weekly meeting 4 Dec 2026 - decisions
1. APPROVED (the week's one rule change): NIFTY-direction gate for stock alerts, STRICT line (call needs NIFTY >= 0 on the day, put needs NIFTY <= 0; indexes not gated; blocked trades tracked silently; no heads-up). Built and pushed 4 Dec evening, live once merged. Review after 2 weeks via lab candidate lift_nifty_gate.
   Notes: the result is sensitive to the line (flat zone 0.1% -> kept alerts +13,872; 0.15% -> -2,940), so no flat zone and no exception for strong stock moves (blocked alerts with a 3%+ own move: 7 alerts, -30,352).
2. Open at the meeting (answers pending from Ajith): profit lock / loss limit values and whether they count as the weekly change; which plan will be traded live and with what capital; heads-up usefulness; real-money criteria; advisor calls list.
3. Not now: time-adjusted volume, promoting heads-ups, moving stops/targets, 1% room gate, lowering the alert threshold, SENSEX/commodities.
4. Data only (no rule), pending approval: spot path logging, trailing last lot test, charges estimate; stop opening silent index-regime trades (keep logging readings).
