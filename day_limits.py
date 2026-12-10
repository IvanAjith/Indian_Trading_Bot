"""Daily profit-lock / loss-limit heads-up (message only; never changes a trade or a rule)."""
import datetime as dt

import config


def day_totals(account, today: str = None) -> dict:
    """Today's alerted paper trades: {'A': pnl, 'B': pnl, 'n': trades}. Open lots are valued at their last seen premium."""
    today = today or dt.date.today().isoformat()
    a = b = ra = rb = 0.0
    n = 0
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
        except Exception:
            continue
    return {"A": round(a, 2), "B": round(b, 2), "A_closed": round(ra, 2), "B_closed": round(rb, 2), "n": n}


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
        if pnl >= lock:
            kind = "PROFIT"
        elif (t[plan + "_closed"] if getattr(config, "DAY_LIMIT_LOSS_ON_CLOSED", True) else pnl) <= -loss:
            kind = "LOSS"
        else:
            continue
        key = f"{plan}_{kind}"          # one PROFIT note and one LOSS note per plan per day
        if sent.get(key) == day:
            continue
        sent[key] = day
        icon = "\U0001F7E2" if kind == "PROFIT" else "\U0001F534"
        todo = ("Real money: <b>book the profit and exit all open trades now.</b>" if kind == "PROFIT"
                else "Real money: <b>exit all open trades and stop for the day.</b>")
        other = "B" if plan == "A" else "A"
        o_cap, o_lock, o_loss, o_name = cfg[other]
        o_state = "limit already reached earlier today" if (sent.get(other + "_PROFIT") == day or sent.get(other + "_LOSS") == day) else f"limit not reached (lock {_inr(o_lock)} / loss {_inr(-o_loss)})"
        lines = [f"\U0001F4CA <b>{name.upper()} - MAX {kind} FOR THE DAY REACHED</b>",
                 f"{icon} Booked at <b>{_dt.datetime.now().strftime('%H:%M')}</b> - {todo}", "",
                 f"{name} on ₹{cap:,.0f}: today <b>{_inr(pnl)}</b> ({100 * pnl / cap:+.1f}% of capital)"
                 + (f" - closed trades {_inr(t[plan + '_closed'])}" if kind == "LOSS" else ""),
                 f"If every day looked like today: about <b>{_inr(pnl * days)}</b> by month end ({days} trading days, before charges)", "",
                 f"{o_name}: today {_inr(t[other])}, {o_state}", "",
                 f"<i>Information only - the bot keeps running and learning. Based on {t['n']} alerted trades today; open trades valued at their last price.</i>"]
        return "\n".join(lines)
    return None
