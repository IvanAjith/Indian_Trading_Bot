"""Daily profit-lock / loss-limit heads-up (message only; never changes a trade or a rule)."""
import datetime as dt

import config


def day_totals(account, today: str = None) -> dict:
    """Today's alerted paper trades: {'A': pnl, 'B': pnl, 'n': trades}. Open lots are valued at their last seen premium."""
    today = today or dt.date.today().isoformat()
    a = b = 0.0
    n = 0
    for p in account.open_positions:
        if getattr(p, "shadow", False) or not str(p.opened_at).startswith(today):
            continue
        last = p.path[-1][1] if p.path else p.entry
        try:
            a += p.plan_a(last)[2]
            b += p.plan_b(last)[2]
            n += 1
        except Exception:
            continue
    return {"A": round(a, 2), "B": round(b, 2), "n": n}


def _inr(x):
    return f"{'+' if x > 0 else '-' if x < 0 else ''}₹{abs(x):,.0f}"


def check(account, state: dict, today: str = None):
    """Return the one Telegram message for today (HTML), or None. Marks state so it is never sent twice in a day."""
    if not getattr(config, "DAY_LIMITS_ENABLED", False) or state.get("day_limit_sent") == (today or dt.date.today().isoformat()):
        return None
    t = day_totals(account, today)
    hits = {}
    for plan, cap, lock, loss in (("A", config.DAY_LIMIT_A_CAPITAL, config.DAY_LIMIT_A_LOCK, config.DAY_LIMIT_A_LOSS),
                                  ("B", config.DAY_LIMIT_B_CAPITAL, config.DAY_LIMIT_B_LOCK, config.DAY_LIMIT_B_LOSS)):
        if t[plan] >= lock:
            hits[plan] = ("PROFIT", cap, lock, loss)
        elif t[plan] <= -loss:
            hits[plan] = ("LOSS", cap, lock, loss)
    if not hits:
        return None
    state["day_limit_sent"] = today or dt.date.today().isoformat()
    days = config.TRADING_DAYS_PER_MONTH
    lines = ["\U0001F4CA <b>DAILY LIMIT REACHED</b>", "<i>Information only - the bot keeps running and learning.</i>", ""]
    for plan in ("A", "B"):
        cap = config.DAY_LIMIT_A_CAPITAL if plan == "A" else config.DAY_LIMIT_B_CAPITAL
        lock = config.DAY_LIMIT_A_LOCK if plan == "A" else config.DAY_LIMIT_B_LOCK
        loss = config.DAY_LIMIT_A_LOSS if plan == "A" else config.DAY_LIMIT_B_LOSS
        name = "Plan A (full plan)" if plan == "A" else "Plan B (1 lot, sell at Target 1)"
        pnl = t[plan]
        if plan in hits:
            kind = hits[plan][0]
            icon = "\U0001F7E2" if kind == "PROFIT" else "\U0001F534"
            head = (f"{icon} <b>{name} on ₹{cap:,.0f}: MAX {kind} for the day reached</b>")
            todo = ("Real money: <b>book the profit and exit all open trades now.</b>" if kind == "PROFIT"
                    else "Real money: <b>exit all open trades and stop for the day.</b>")
        else:
            head = f"⚪ <b>{name} on ₹{cap:,.0f}</b>: limit not reached"
            todo = f"(limit: lock {_inr(lock)} / loss {_inr(-loss)})"
        lines += [head, f"Today: <b>{_inr(pnl)}</b> ({100 * pnl / cap:+.1f}% of capital)", todo,
                  f"If every day looked like today: about <b>{_inr(pnl * days)}</b> by month end ({days} trading days, "
                  f"before charges)", ""]
    lines.append(f"<i>Based on {t['n']} alerted trades today; open trades valued at their last price.</i>")
    return "\n".join(lines)
