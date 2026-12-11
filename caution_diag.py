"""Live read of the UNDERLYING for the early-caution message (message text only; never changes a trade, score or rule).

Answers, from what the stock is doing right now: did the stock move against the trade or is the premium just bleeding, did the move
get rejected at a day / previous-day level, and which of the things the alert expected are no longer true."""
import config


class Lines(list):
    """The message lines, plus `.summary`: a small dict that is logged on the trade row so the weekly review can test the reading."""
    summary = None


def _sign(pos) -> int:
    return 1 if pos.option_type == "CE" else -1          # +1: we want the underlying to go UP


def _pct(a, b):
    return (a / b - 1) * 100 if a and b else None


def _fmt(x):
    return f"{x:,.2f}".rstrip("0").rstrip(".") if x is not None else "-"


def _tick(ok):
    return "✅" if ok else "❌"


def _extremes(pos, spot_now):
    """(best, worst) underlying seen since entry, in the trade's favour / against it, from the spot path."""
    ctx = pos.context or {}
    entry_spot = ctx.get("spot")
    pts = [(c, float(s)) for c, s in (pos.spot_path or []) if s]
    if spot_now:
        pts.append(("now", float(spot_now)))
    if not pts or not entry_spot:
        return None, None
    sgn = _sign(pos)
    best = max(pts, key=lambda p: sgn * p[1])
    worst = min(pts, key=lambda p: sgn * p[1])
    return best, worst


def diagnose(pos, price, spot_now=None, intraday_now=None, nifty_now_pct=None, mode="caution") -> list:
    """Return a list of HTML lines (empty if there is not enough data). Every input may be missing; it then skips that part."""
    ctx = pos.context or {}
    entry_spot = ctx.get("spot")
    sgn = _sign(pos)
    side_word = "up" if sgn > 0 else "down"
    against_word = "down" if sgn > 0 else "up"
    lines, fails, checks = Lines(), 0, 0
    rejected = False
    flipped = []
    if not spot_now and pos.spot_path:
        spot_now = float(pos.spot_path[-1][1])
    if not entry_spot or not spot_now:
        return []
    drop = (1 - price / pos.entry) * 100
    move = _pct(spot_now, entry_spot)                    # raw % move of the underlying since entry
    fav = move * sgn                                      # % in the trade's favour (negative = against)
    lines.append(f"<b>What the stock is doing</b> ({pos.symbol}): ₹{_fmt(entry_spot)} at entry → ₹{_fmt(spot_now)} now "
                 f"({move:+.2f}%, {'about flat' if abs(fav) < 0.1 else ('with the trade' if fav > 0 else 'AGAINST the trade')}; the trade needs it to go {side_word}).")
    # --- cause: stock against, flat, or with us
    if mode == "giveback":
        if fav <= -0.1:
            cause = (f"The stock has moved back through your entry level ({abs(fav):.2f}% {against_word} against you) - the early move has failed "
                     "and reversed.")
        elif fav < 0.15:
            cause = ("The stock has given back its early move and is hovering around your entry level - the momentum has gone, and time decay "
                     "now works against the option.")
        else:
            cause = (f"The stock is still {fav:.2f}% in your favour, but the option has lost its gains - falling IV / time decay, not direction.")
    elif fav <= -0.25:
        cause = (f"The stock has moved {abs(fav):.2f}% {against_word} against you while the option lost {drop:.1f}% - "
                 "the loss comes from the stock reversing, not just from time.")
    elif fav < 0.1:
        cause = (f"The stock has barely moved ({fav:+.2f}%), yet the option is down {drop:.1f}% - this looks like time decay / falling IV "
                 "bleeding the premium, not a reversal. It needs the stock to start moving soon.")
    else:
        cause = (f"The stock is {fav:.2f}% in your favour but the option is still down {drop:.1f}% - the premium is being hit by "
                 "falling IV / time decay, not by direction.")
    lines.append(cause)
    # --- rejection / levels
    best, worst = _extremes(pos, spot_now)
    day_hi = (intraday_now or {}).get("day_high")
    day_lo = (intraday_now or {}).get("day_low")
    prev_hi = (intraday_now or {}).get("prev_high")
    prev_lo = (intraday_now or {}).get("prev_low")
    if best and entry_spot:
        best_gain = _pct(best[1], entry_spot) * sgn
        giveback = (best[1] - spot_now) * sgn
        if best_gain >= 0.15 and giveback >= 0.15 * entry_spot / 100:
            lvl = ""
            ref = (day_hi if sgn > 0 else day_lo)
            ref2 = (prev_hi if sgn > 0 else prev_lo)
            for name, v in (("today's " + ("high" if sgn > 0 else "low"), ref), ("yesterday's " + ("high" if sgn > 0 else "low"), ref2)):
                if v and abs(best[1] / v - 1) * 100 <= 0.35:
                    rejected = True
                    lvl = f" right at {name} (₹{_fmt(v)}) - the move was rejected there"
                    break
            when = "" if best[0] == "now" else f" at {best[0][:5]}"
            lines.append(f"It first went {side_word} to ₹{_fmt(best[1])}{when} ({best_gain:+.2f}% in your favour){lvl}, and then gave it back.")
    # --- the things the alert expected: then vs now
    intr0 = ctx.get("intraday") or {}
    rows = []
    if intr0.get("ema_up_15m") is not None and intraday_now and intraday_now.get("ema_up_15m") is not None:
        was = bool(intr0["ema_up_15m"]) == (sgn > 0)
        now_ok = bool(intraday_now["ema_up_15m"]) == (sgn > 0)
        rows.append((was, now_ok, "15-minute trend (EMA9 vs EMA20) with the trade"))
    if intr0.get("above_vwap") is not None and intraday_now and intraday_now.get("above_vwap") is not None:
        was = bool(intr0["above_vwap"]) == (sgn > 0)
        now_ok = bool(intraday_now["above_vwap"]) == (sgn > 0)
        vw = intraday_now.get("vwap")
        rows.append((was, now_ok, "price on the right side of the day average (VWAP" + (f" ₹{_fmt(vw)}" if vw else "") + ")"))
    rows.append((True, fav >= -0.1, "stock above your entry level" if sgn > 0 else "stock below your entry level"))
    n0, n1 = ctx.get("nifty_chg_pct"), nifty_now_pct
    if n1 is not None:
        agree_now = (n1 >= 0) == (sgn > 0)
        agree_was = True if n0 is None else ((n0 >= 0) == (sgn > 0))
        rows.append((agree_was, agree_now, f"NIFTY direction with the trade (now {n1:+.2f}% vs yesterday)"))
    if rows:
        lines.append("<b>What the alert expected vs now</b>")
        for was, now_ok, label in rows:
            checks += 1
            fails += 0 if now_ok else 1
            if was and not now_ok:
                flipped.append(label.split(' (')[0])
            flip = "" if was == now_ok else (" ← turned against you" if was and not now_ok else " (improved)")
            lines.append(f"{_tick(now_ok)} {label}{flip}")
    # --- reading
    if fav <= -0.25 and fails >= 2:
        key = "confirming"
        verdict = ("Reading: the stock has reversed. Exiting around cost is the safer side." if mode == "giveback"
                   else "Reading: the stock is confirming the loss (reversal). Exiting early is the safer side.")
    elif fav >= -0.1 and fails <= 1:
        key = "bleed"
        verdict = ("Reading: the stock has not reversed, but the momentum has faded and the stop is far below - protecting cost is your call."
                   if mode == "giveback" else
                   "Reading: the stock has NOT turned; mainly premium bleed. The setup is intact but needs a stock move soon - your call.")
    else:
        key = "mixed"
        verdict = ("Reading: mixed - the stock is leaning against you but not decisively. If you want to protect cost, do it now; the stop is far below."
                   if mode == "giveback" else
                   "Reading: mixed - the stock is leaning against you but not decisively. Watch the next 5-10 minutes; the stop still protects you.")
    lines.append(f"<i>{verdict}</i>")
    lines.summary = {"reading": key, "stock_move_pct": round(move, 2), "in_favour_pct": round(fav, 2), "checks_failed": fails, "checks": checks,
                     "flipped": flipped, "rejected_at_level": rejected, "option_drop_pct": round(drop, 1)}
    return lines
