"""Daily profit-lock / loss-limit heads-up (message only; never changes a trade or a rule)."""
import datetime as dt

import config


def day_totals(account, today: str = None) -> dict:
    """Today's alerted paper trades: {'A': pnl, 'B': pnl, 'n': trades}. Open lots are valued at their last seen premium."""
    today = today or dt.date.today().isoformat()
    a = b = ra = rb = 0.0
    n = t1_hits = open_n = 0
    open_risk = 0.0
    open_list = []
    open_list_b = []
    open_risk_b = 0.0
    for p in account.open_positions:
        if getattr(p, "shadow", False) or not str(p.opened_at).startswith(today):
            continue
        last = p.path[-1][1] if p.path else p.entry
        try:
            a += p.plan_a(last)[2]
            b += p.plan_b(last)[2]
            ra += sum(f.pnl for f in p.fills)                      # money actually booked so far
            if getattr(p, "t1_price", 0) > 0 or p.status == "CLOSED":
                rb += p.plan_b(last)[2]                            # Plan B's lot is closed once T1 hit or the trade is closed
            n += 1
            if p.t1_price > 0 or any(f.level in ("T1", "T2", "T3") for f in p.fills):
                t1_hits += 1
            if p.status != "CLOSED" and p.lots_remaining > 0:
                open_n += 1
                give = max(0.0, last - p.stoploss) * p.lots_remaining * p.lot_size     # what the open lots could give back if they hit their stop
                open_risk += give
                line = f"{p.symbol} {p.strike:g} {p.option_type}: now {last:.2f}, could give back about ₹{give:,.0f} if it falls to the stop {p.stoploss:.2f}"
                open_list.append(line)
                if not p.t1_price > 0:              # Plan B already sold its lot at Target 1, so only trades still waiting for T1 can cost it
                    open_list_b.append(line)
                    open_risk_b += give
        except Exception:
            continue
    return {"A": round(a, 2), "B": round(b, 2), "A_closed": round(ra, 2), "B_closed": round(rb, 2), "n": n, "t1_hits": t1_hits,
            "open_n": open_n, "open_risk": round(open_risk, 2), "open_list": open_list,
            "open_list_b": open_list_b, "open_risk_b": round(open_risk_b, 2)}


def _inr(x):
    return f"{'+' if x > 0 else '-' if x < 0 else ''}₹{abs(x):,.0f}"


def check(account, state: dict, today: str = None):
    """Return the next Telegram message (HTML) or None. Each plan gets its OWN note, at most once a day, the first time it reaches its
    profit lock or loss limit (so Plan B still gets its note if it reaches its limit after Plan A already sent one)."""
    import datetime as _dt
    if not getattr(config, "DAY_LIMITS_ENABLED", False):
        return None
    day = today or dt.date.today().isoformat()
    sent = state.setdefault("day_limit_sent", {})
    if not isinstance(sent, dict):
        sent = state["day_limit_sent"] = {}
    t = day_totals(account, day)
    days = config.TRADING_DAYS_PER_MONTH
    cfg = {"A": (config.DAY_LIMIT_A_CAPITAL, config.DAY_LIMIT_A_LOCK, config.DAY_LIMIT_A_LOSS, "Plan A (full plan)"),
           "B": (config.DAY_LIMIT_B_CAPITAL, config.DAY_LIMIT_B_LOCK, config.DAY_LIMIT_B_LOSS, "Plan B (1 lot, sell at Target 1)")}
    for plan in ("A", "B"):
        cap, lock, loss, name = cfg[plan]
        pnl = t[plan]
        protect = getattr(config, "DAY_LIMIT_PROFIT_MODE", "lock") == "protect"
        if protect and pnl >= config.DAY_PROTECT_MIN_PNL and t["t1_hits"] >= config.DAY_PROTECT_MIN_T1_HITS and t["open_n"] > 0:
            kind = "PROTECT"
        elif not protect and pnl >= lock:
            kind = "PROFIT"
        elif (t[plan + "_closed"] if getattr(config, "DAY_LIMIT_LOSS_ON_CLOSED", True) else pnl) <= -loss:
            kind = "LOSS"
        else:
            continue
        key = f"{plan}_{kind}"          # one PROFIT note and one LOSS note per plan per day
        if sent.get(key) == day:
            continue
        sent[key] = day
        icon = "\U0001F534" if kind == "LOSS" else "\U0001F7E2"
        todo = ("Real money: <b>book the profit and exit all open trades now.</b>" if kind == "PROFIT"
                else "Real money: <b>exit all open trades and stop for the day.</b>" if kind == "LOSS"
                else "Real money: <b>consider exiting the open trades now to keep the day's profit.</b>")
        other = "B" if plan == "A" else "A"
        o_cap, o_lock, o_loss, o_name = cfg[other]
        o_state = "limit already reached earlier today" if (sent.get(other + "_PROFIT") == day or sent.get(other + "_LOSS") == day) else f"limit not reached (lock {_inr(o_lock)} / loss {_inr(-o_loss)})"
        head = (f"{name.upper()} - PROTECT TODAY'S PROFIT" if kind == "PROTECT" else f"{name.upper()} - MAX {kind} FOR THE DAY REACHED")
        extra = []
        if kind == "PROTECT":
            lst, risk = (t["open_list"], t["open_risk"]) if plan == "A" else (t["open_list_b"], t["open_risk_b"])
            extra = [f"{t['t1_hits']} of today's trades have reached Target 1; still open:" + ("" if lst else " nothing that can still cost this plan")] + \
                    [f"• {x}" for x in lst[:5]] + [f"If those fell to their stops you could give back about <b>₹{risk:,.0f}</b>"
                    + (" (exiting Plan A also gives up their later targets)." if plan == "A" else "."), ""]
        lines = [f"\U0001F4CA <b>{head}</b>",
                 f"{icon} {'At' if kind == 'PROTECT' else 'Booked at'} <b>{_dt.datetime.now().strftime('%H:%M')}</b> - {todo}", "",
                 *extra,
                 f"{name} on ₹{cap:,.0f}: today <b>{_inr(pnl)}</b> ({100 * pnl / cap:+.1f}% of capital)"
                 + (f" - closed trades {_inr(t[plan + '_closed'])}" if kind == "LOSS" else ""),
                 f"If every day looked like today: about <b>{_inr(pnl * days)}</b> by month end ({days} trading days, before charges)", "",
                 f"{o_name}: today {_inr(t[other])}, {o_state}", "",
                 f"<i>Information only - the bot keeps running and learning. Based on {t['n']} alerted trades today; open trades valued at their last price.</i>"]
        return "\n".join(lines)
    return None


def record(account, state: dict, today: str = None) -> None:
    """Backend log for learning (independent of Telegram): journal/daylimits-<date>.jsonl, at most one line a minute plus one line the first time
    each event happens (fixed +5,000 lock level, protect conditions, loss limit), so the weekly review can compare every limit idea afterwards."""
    import json
    import os
    try:
        day = today or dt.date.today().isoformat()
        now = dt.datetime.now()
        t = day_totals(account, day)
        ev = state.setdefault("day_limit_events", {})
        fired = []
        for plan, lock, loss in (("A", config.DAY_LIMIT_A_LOCK, config.DAY_LIMIT_A_LOSS), ("B", config.DAY_LIMIT_B_LOCK, config.DAY_LIMIT_B_LOSS)):
            checks = {"lock": t[plan] >= lock,
                      "protect": t[plan] >= config.DAY_PROTECT_MIN_PNL and t["t1_hits"] >= config.DAY_PROTECT_MIN_T1_HITS and t["open_n"] > 0,
                      "loss_closed": t[plan + "_closed"] <= -loss, "loss_open": t[plan] <= -loss}
            for kind, hit in checks.items():
                key = f"{plan}_{kind}_{day}"
                if hit and key not in ev:
                    ev[key] = now.strftime("%H:%M:%S")
                    fired.append(f"{plan}_{kind}")
        last = state.get("day_limit_logged")
        if not fired and last and (now.timestamp() - last) < 60:
            return
        state["day_limit_logged"] = now.timestamp()
        line = {"date": day, "time": now.strftime("%H:%M:%S"), "A": t["A"], "B": t["B"], "A_closed": t["A_closed"], "B_closed": t["B_closed"],
                "t1_hits": t["t1_hits"], "open_n": t["open_n"], "open_risk": t["open_risk"], "trades": t["n"], "events": fired}
        with open(os.path.join(config.JOURNAL_DIR, f"daylimits-{day}.jsonl"), "a", encoding="utf-8") as fh:
            fh.write(json.dumps(line) + "\n")
    except Exception as exc:                 # logging must never disturb the session
        print(f"[monitor] day-limit log failed (not fatal): {exc}")
