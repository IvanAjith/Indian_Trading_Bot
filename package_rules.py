"""The 28 Dec 2026 'package' rules, one place for the live bot (main.py) and the nightly rule lab (rule_lab.py), so they can never drift apart.

Decided at the 24 Dec 2026 meeting (user: "promote the full package", live from Monday 28 Dec). Evidence: replay of 21 sessions, Plan B
+7.8% against +0.5% for the rules before it, and the two out-of-sample days (23-24 Dec: 4 of 5 trades reached Target 1). Each rule applies to
STOCK alerts only (indexes are not touched), except the 13:30 alert cutoff which is config.NO_ALERTS_AFTER and applies to every alert.

  1. early threshold: a stock alert needs score 65 (not 70) before 11:00
  2. volume: the stock's volume ratio must be between 0.8x and 10x its 20-day average (weak volume and stale/implausible readings are out)
  3. cutoff: no alert from 13:30 (config.NO_ALERTS_AFTER; silent tracking carries on until SILENT_TRACK_UNTIL)
  4. premium: the contract's entry price must be at least Rs 5
  5. puts: a stock put needs NIFTY at -0.5% or lower versus yesterday's close (calls keep the 0.2% dead zone)

Switch everything off with config.PACKAGE_LIVE = False (and NO_ALERTS_AFTER back to "14:45").
"""
import config


def enabled() -> bool:
    return bool(getattr(config, "PACKAGE_LIVE", False))


def alert_score(is_index: bool, hhmm: str) -> float:
    """The score a signal needs to become an ENTRY ALERT at this clock time."""
    base = config.ALERT_SCORE
    if enabled() and not is_index and hhmm < config.EARLY_ALERT_UNTIL:
        return min(base, config.EARLY_ALERT_SCORE)
    return base


def volume_ok(is_index: bool, ratio) -> bool:
    if not enabled() or is_index:
        return True
    return config.STOCK_VOLUME_RATIO_MIN <= (ratio or 0) <= config.STOCK_VOLUME_RATIO_MAX


def premium_ok(is_index: bool, entry) -> bool:
    if not enabled() or is_index:
        return True
    return (entry or 0) >= config.STOCK_MIN_PREMIUM


def put_nifty_ok(is_index: bool, option_type: str, nifty_chg_pct) -> bool:
    """A stock put needs NIFTY at least STOCK_PUT_MIN_NIFTY_DOWN_PCT below yesterday's close (missing NIFTY data does not pass)."""
    if not enabled() or is_index or option_type != "PE":
        return True
    return nifty_chg_pct is not None and nifty_chg_pct <= -config.STOCK_PUT_MIN_NIFTY_DOWN_PCT


def tags() -> list:
    """Short names stamped on every journal row (journal.active_gates)."""
    if not enabled():
        return []
    return [f"pkg_early{config.EARLY_ALERT_SCORE:g}", f"pkg_vol{config.STOCK_VOLUME_RATIO_MIN:g}-{config.STOCK_VOLUME_RATIO_MAX:g}",
            f"pkg_premium{config.STOCK_MIN_PREMIUM:g}", f"pkg_put_nifty{config.STOCK_PUT_MIN_NIFTY_DOWN_PCT:g}"]
