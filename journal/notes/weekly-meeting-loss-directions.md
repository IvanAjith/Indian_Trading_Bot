# Friday 4 Dec weekly meeting - Ajith's request: find every direction behind the losses, and how to get at least break-even or profit

Facts so far (21 alerts, 26 Nov - 2 Dec, net -Rs 380):
- ALL_TARGETS 3 calls +28,427; trailing stop 1 call +7,340; back to cost after T1 2 calls +3,330 (the profit makers).
- SQUARE_OFF 12 calls, 3 wins, net -12,656. All 12 were entered at 13:18 or later (average 63 minutes open); peak gains were -1% to +9%, 8 of 12 never reached +4%. They did not fail: they ran out of time.
- STOP_BEFORE_T1 3 calls, 0 wins, net -26,820 (ADANIPORTS -11,134, LICHSGFIN -8,020, BEL -7,666). Few calls, biggest damage: 2 of the 3 were chased/after-the-move alerts.

Directions to analyse for the meeting (each with data and a recommendation, labelled lab-test / build on approval):
1. Time left: late entries (after ~13:00) cannot reach T1 in the time left; cutoff time, time-scaled targets, or a time-based exit.
2. Alert after the move / chased entries (1 win of 6, -15,360); volume timing; freshness gate.
3. The three stop-outs: stop distance (~19%) vs T1 (~14%) geometry; stop placement; position size on stop-outs.
4. Market direction: against-market alerts (1 win of 5); index regime signal (not working yet).
5. Option premium decay (theta) and strike choice: OTM/cheaper strikes, delta, expiry week.
6. Liquidity and fills: thin contracts (APLAPOLLO PE ~9 lots), no bid/ask check, paper P&L at last price.
7. Exit plan: T1/T2/T3 partial booking, cost-to-cost stop, trailing stop, square-off rule for trades going nowhere.
8. Score threshold and parts: volume time-of-day, flat OI, momentum; heads-up promotion.
9. Position size and loss cap (worst-case Rs 4,000 per lot; capital peaks above Rs 1 lakh).
10. No-trade conditions: choppy/range days, repeat index alerts, number of alerts per day.
Goal: at least break-even every week, then profit; one rule change per week, only with approval.

## Added 3 Dec (from Ajith): CE vs PE by market direction
Bearish day: CE 0/3 (-23.3k), PE winning. See 2026-12-03-ce-vs-pe-bearish-day.md. Agenda item: market-direction gate.
