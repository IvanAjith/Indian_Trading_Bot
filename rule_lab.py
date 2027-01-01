"""
rule_lab.py
-----------
The nightly learning loop. The LIVE rules stay fixed all week; every night this script replays CANDIDATE rules on the journal
and reports what each would have done, so the weekly meeting can decide from evidence (and from days the candidate had not
seen when it was proposed) instead of from a rule fitted to one day.

  python rule_lab.py --journal-dir journal [--date YYYY-MM-DD] [--telegram]

Writes   <journal-dir>/lab/<date>.md      tonight's report (data checks, today's winners vs losers, candidates tonight)
         <journal-dir>/lab/candidates.md  cumulative table per candidate: in-sample vs out-of-sample, and the trade-off

How a candidate is judged
  * In-sample  = days up to and including the day it was proposed (it was shaped by them: do not trust those numbers).
  * Out-of-sample = later days with clean data. Only these count as evidence.
  * Trade-off per candidate: winners it would have dropped, losers it would have avoided, new alerts it would have added.
  * Fewer than MIN_OOS_ALERTS out-of-sample alerts = "too early to say".
Replay limits (be honest when reading it): only trades that were opened are in the journal (alerts, and silent trades with a
score of 60 or more); the one-alert-per-name rule is approximated (earliest qualifying row per name per day); results are paper
fills with 1% slippage.
"""

import argparse
import collections
import datetime as _dt
import os
import sys

import config
import package_rules
import screener
import weekly_review as wr

MIN_OOS_ALERTS = 30
# Days whose volume factor was unreliable (the 4-hour cached daily candle): usable for the in-sample story only.
STALE_VOLUME_DATES = {"2026-11-25", "2026-11-26"}
# Days whose journal is INCOMPLETE (trades still open when the session was cut off are missing, so the rows over-represent early stop-outs).
INCOMPLETE_DAYS = {"2026-11-27": "session killed at 15:00 by GitHub's 6-hour job limit; trades still open then are missing"}
REQUIRED_FIELDS = ("score", "rsi", "oi_signal", "spot_chg_pct", "entry_clock", "volume_ratio")


# ---- facts about one journal row ---------------------------------------------------------------------------------------
def is_stock(r):
    return not r.get("is_index")


def nifty_agrees(r):
    """True unless this is a stock trade against NIFTY's move today (strict: a call needs NIFTY >= 0, a put <= 0; no data passes)."""
    if not is_stock(r) or r.get("nifty_chg_pct") is None:
        return True
    band = getattr(config, "NIFTY_DEAD_ZONE_PCT", 0.0) or 0.0       # the live gate: a call needs NIFTY >= +band, a put <= -band (0 = strict sign only)
    return (r["nifty_chg_pct"] >= band) if r.get("option_type") == "CE" else (r["nifty_chg_pct"] <= -band)


def moved_pct(r):
    chg = r.get("spot_chg_pct")
    if chg is None:
        return 0.0
    return chg if r.get("option_type") == "CE" else -chg


def oi_aligned(r):
    return (r.get("option_type") == "CE" and r.get("oi_signal") == "long_buildup") or \
           (r.get("option_type") == "PE" and r.get("oi_signal") == "short_buildup")


def oi_against(r):
    return (r.get("option_type") == "CE" and r.get("oi_signal") == "short_buildup") or \
           (r.get("option_type") == "PE" and r.get("oi_signal") == "long_buildup")


def stretched(r):
    rsi = r.get("rsi")
    if rsi is None:
        return False
    return (r.get("option_type") == "CE" and rsi >= config.STRETCHED_RSI_HIGH) or \
           (r.get("option_type") == "PE" and rsi <= config.STRETCHED_RSI_LOW)


def live_score(r):
    """The score under the CURRENT live rules. Rows written under older rules are converted with the same adjustments:
    v1 rows (no version) get the OI/stretched/continuation adjustments; v1 and v2 rows get the time-of-day tilt (v3, 7 Dec)."""
    ver = r.get("rules_version")
    s = r.get("score") or 0.0
    if ver == config.RULES_VERSION:
        return s
    if ver != "v2-2026-11-26":
        if config.OI_DIRECTION_AWARE and oi_against(r):
            s += screener.W_OI * (45.0 - screener.OI_SCORE_MAX)
        st = stretched(r)
        if st and is_stock(r):
            s -= config.STRETCHED_RSI_PENALTY
        if (not st and moved_pct(r) >= config.CONTINUATION_MIN_MOVE_PCT and oi_aligned(r)):
            s += config.CONTINUATION_BONUS
    if config.TIME_TILT_LIVE and r.get("entry_clock"):
        s += screener.time_tilt(r["entry_clock"])
    return s


# ---- candidate rules (each is a delta on the live score and/or a gate) ------------------------------------------------
def _rsi_cap(r, cap=65.0):
    rsi = r.get("rsi")
    if rsi is None:
        return 0.0
    ce = r.get("option_type") == "CE"
    excess = (rsi - cap) if ce else ((100 - cap) - rsi)
    return -screener.W_MOM * 2.0 * excess if excess > 0 else 0.0


def _vol_points(r):
    """The volume part of the score (0-100) implied by the row's volume ratio."""
    v = r.get("volume_ratio")
    if v is None:
        return 40.0
    return min(100.0, max(0.0, (v - 1.0) * 60.0 + 40.0))


def _clock(r):
    return r.get("entry_clock") or "00:00"


_NIFTY_PATH = {}        # date -> [(HH:MM, NIFTY day change %)], loaded by load_nifty_paths() from the journal's regime-<date>.jsonl files


def load_nifty_paths(journal_dir):
    """The NIFTY intraday path of each day (from the silent regime log), used only by replay candidates that need to know how NIFTY moved EARLIER today."""
    import glob
    import json
    _NIFTY_PATH.clear()
    for f in sorted(glob.glob(os.path.join(journal_dir or "", "regime-*.jsonl"))):
        day = os.path.basename(f)[7:17]
        pts = []
        try:
            for line in open(f, encoding="utf-8"):
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if d.get("symbol") == "NIFTY" and d.get("day_change_pct") is not None and d.get("time"):
                    pts.append((d["time"][:5], d["day_change_pct"]))
        except OSError:
            continue
        _NIFTY_PATH[day] = pts


def _chop(r, thr=0.1):
    """True if, before this entry, NIFTY had already been at least +thr% AND at least -thr% versus yesterday's close today (a whipsaw day).
    No NIFTY path for the day -> False (never blocks on missing data)."""
    clk = r.get("entry_clock") or "99:99"
    path = [c for t, c in _NIFTY_PATH.get(r.get("date"), []) if t <= clk]
    return bool(path) and max(path) >= thr and min(path) <= -thr


def _no_chase(rows, idx, pct):
    keep = set()
    for i in idx:
        a = rows[i]
        firsts = [x for x in rows if x is not a and x.get("date") == a.get("date") and x.get("symbol") == a.get("symbol")
                  and x.get("option_type") == a.get("option_type") and is_stock(x) and (x.get("entry_clock") or "") < (a.get("entry_clock") or "")
                  and (x.get("entry") or 0) > 0]
        if firsts:
            first = min(firsts, key=lambda x: x.get("entry_clock") or "")
            if (a.get("entry") or 0) / first["entry"] * 100 - 100 >= pct:
                continue
        keep.add(i)
    return keep


CANDIDATES = [
    {"name": "no_alert_after_13", "proposed": "2026-12-09",
     "desc": "no alert at 13:00 or later (silent tracking continues): alerts after 13:00 so far reached T1 3 of 25 times",
     "delta": lambda r: 0.0, "gate": lambda r: _clock(r) < "13:00"},
    {"name": "no_alert_after_14", "proposed": "2026-12-09",
     "desc": "no alert at 14:00 or later (silent tracking continues)",
     "delta": lambda r: 0.0, "gate": lambda r: _clock(r) < "14:00"},
    {"name": "morning_only_before_12", "proposed": "2026-12-04",
     "desc": "no alert at 12:00 or later (silent tracking continues); the afternoon entries reached Target 1 only 12-29% of the time vs 53% for 10:00-11:00",
     "delta": lambda r: 0.0, "gate": lambda r: _clock(r) < "12:00"},
    {"name": "morning_window_10_11", "proposed": "2026-12-04",
     "desc": "alerts only for entries 10:00-10:59 (the strongest hour so far; very few alerts, so a hint only)",
     "delta": lambda r: 0.0, "gate": lambda r: "10:00" <= _clock(r) < "11:00"},
    {"name": "time_tilt_5", "proposed": "2026-12-04",
     "desc": "score +5 for entries 10:00-11:59 (more morning calls) and -5 from 12:00 (fewer afternoon calls); shadow-logged live (parts.time_tilt), replayed here",
     "delta": lambda r: 0.0 if config.TIME_TILT_LIVE else screener.time_tilt(_clock(r)), "gate": lambda r: True},
    {"name": "rsi_cap_65", "proposed": "2026-11-26",
     "desc": "momentum earns no extra credit for RSI above 65 (calls) / below 35 (puts)",
     "delta": _rsi_cap, "gate": lambda r: True},
    {"name": "stretched_penalty_10", "proposed": "2026-11-26",
     "desc": "stretched-trend penalty doubled (stocks): -10 instead of -5",
     "delta": lambda r: -config.STRETCHED_RSI_PENALTY if (stretched(r) and is_stock(r)) else 0.0, "gate": lambda r: True},
    {"name": "continuation_bonus_10", "proposed": "2026-11-26",
     "desc": "continuation profile bonus raised to +10 (from +6)",
     "delta": lambda r: 4.0 if (not stretched(r) and moved_pct(r) >= config.CONTINUATION_MIN_MOVE_PCT and oi_aligned(r)) else 0.0,
     "gate": lambda r: True},
    {"name": "oi_must_agree", "proposed": "2026-11-26",
     "desc": "no alert unless open interest agrees with the trade (stocks)",
     "delta": lambda r: 0.0, "gate": lambda r: (not is_stock(r)) or oi_aligned(r)},
    {"name": "move_1pct_with_trade", "proposed": "2026-11-26",
     "desc": "no stock alert unless the stock is already 1%+ in the trade's direction today",
     "delta": lambda r: 0.0, "gate": lambda r: (not is_stock(r)) or moved_pct(r) >= 1.0},
    {"name": "volume_credit_only_if_move_agrees", "proposed": "2026-11-27",
     "desc": "volume only earns its points when today's move agrees with the trade (high volume on a rally is no support for a put)",
     "delta": lambda r: (-screener.W_VOL * (_vol_points(r) - 40.0)) if (_vol_points(r) > 40.0 and moved_pct(r) < 0) else 0.0,
     "gate": lambda r: True},
    {"name": "daily_price_vs_ema9", "proposed": "2026-11-27",
     "desc": "no stock alert unless the stock's price is on the right side of its DAILY EMA9 (above for a call, below for a put); rows without the data pass",
     "delta": lambda r: 0.0,
     "gate": lambda r: (not is_stock(r)) or (r.get("trend_daily") or {}).get("price_vs_ema9_pct") is None or
                       ((r["trend_daily"]["price_vs_ema9_pct"] >= 0) == (r.get("option_type") == "CE"))},
    {"name": "daily_ema_gap_1pct", "proposed": "2026-11-27",
     "desc": "no stock alert unless the DAILY EMA9/EMA20 gap is at least 1% in the trade's direction (a real trend, not a thin one); rows without the data pass",
     "delta": lambda r: 0.0,
     "gate": lambda r: (not is_stock(r)) or (r.get("trend_daily") or {}).get("ema_gap_pct") is None or
                       (((r["trend_daily"]["ema_gap_pct"] if r.get("option_type") == "CE" else -r["trend_daily"]["ema_gap_pct"])) >= 1.0)},
    {"name": "continuation_late_day", "proposed": "2026-11-27",
     "desc": "the continuation bonus counts only once the day's direction is established (entry 11:30 or later) and is raised there (+8 more); an early 'continuation' (first 2 hours) loses its +6",
     "delta": lambda r: (0.0 if not (not stretched(r) and moved_pct(r) >= config.CONTINUATION_MIN_MOVE_PCT and oi_aligned(r))
                         else (-config.CONTINUATION_BONUS if (r.get("entry_clock") or "") < "11:30" else 8.0)),
     "gate": lambda r: True},
    {"name": "room_to_level_1pct", "proposed": "2026-11-27",
     "desc": "no alert unless there is at least 1% of room to the next support (put) / resistance (call) - the next level from the 20-day high/low, previous day high/low, pivots and round numbers; rows without levels pass",
     "delta": lambda r: 0.0,
     "gate": lambda r: ((r.get("trend_daily") or {}).get("levels") or {}).get("room_up_pct" if r.get("option_type") == "CE" else "room_down_pct") is None
                       or ((r["trend_daily"]["levels"]["room_up_pct"] if r.get("option_type") == "CE" else r["trend_daily"]["levels"]["room_down_pct"]) >= 1.0)},
    {"name": "alert_score_73", "proposed": "2026-11-27",
     "desc": "raise the alert score from 70 to 73 (the 70-72.9 band went 0 for 4 on 26-27 Nov)",
     "delta": lambda r: -3.0, "gate": lambda r: True},
    {"name": "nifty_with_trade", "proposed": "2026-11-27",
     "desc": "no stock alert unless NIFTY's move today agrees with the trade (a call needs NIFTY flat or up, a put needs it flat or down)",
     "delta": lambda r: 0.0,
     "gate": lambda r: (not is_stock(r)) or r.get("nifty_chg_pct") is None or
                       ((r["nifty_chg_pct"] >= 0) if r.get("option_type") == "CE" else (r["nifty_chg_pct"] <= 0))},
    {"name": "lift_nifty_gate", "proposed": "2026-12-04",
     "desc": "UNDO the live NIFTY-direction gate (4 Dec): shows what the gate blocks - positive 'better' here means the gate is costing money",
     "delta": lambda r: 0.0, "gate": lambda r: True, "lifts_nifty_gate": True},
    {"name": "nifty_flat_zone_0_2", "proposed": "2026-12-11",
     "desc": "replace the strict NIFTY gate by one with a flat zone: a stock call needs NIFTY at -0.2% or better, a put needs NIFTY at +0.2% or lower (NIFTY within 0.2% of yesterday's close blocks nothing)",
     "delta": lambda r: 0.0, "lifts_nifty_gate": True,
     "gate": lambda r: (not is_stock(r)) or r.get("nifty_chg_pct") is None or
                       ((r["nifty_chg_pct"] >= -0.2) if r.get("option_type") == "CE" else (r["nifty_chg_pct"] <= 0.2))},
    {"name": "nifty_dead_zone_0_1", "proposed": "2026-12-14",
     "desc": "no stock alert while NIFTY is flat: a call needs NIFTY at +0.1% or better and a put at -0.1% or lower (the strict gate lets a call through at +0.01% and a put at -0.01%; stock alerts with NIFTY within 0.1% of flat reached T1 3 of 12 times, Plan A -17,617)",
     "delta": lambda r: 0.0, "lifts_nifty_gate": True,
     "gate": lambda r: (not is_stock(r)) or r.get("nifty_chg_pct") is None or
                       ((r["nifty_chg_pct"] >= 0.1) if r.get("option_type") == "CE" else (r["nifty_chg_pct"] <= -0.1))},
    {"name": "nifty_dead_zone_0_2", "proposed": "2026-12-14",
     "desc": "same as nifty_dead_zone_0_1 with a 0.2% dead zone (stock alerts with NIFTY 0.1-0.2% from flat also did badly: 2 of 8 reached T1)",
     "delta": lambda r: 0.0, "lifts_nifty_gate": True,
     "gate": lambda r: (not is_stock(r)) or r.get("nifty_chg_pct") is None or
                       ((r["nifty_chg_pct"] >= 0.2) if r.get("option_type") == "CE" else (r["nifty_chg_pct"] <= -0.2))},
    {"name": "no_chop_day_0_1", "proposed": "2026-12-15",
     "desc": "no stock alert once NIFTY has already been both +0.1% and -0.1% versus yesterday's close earlier today (a whipsaw day; alerts after such swings reached T1 12 of 48 times, Plan A -80,892, against 19 of 38 on calm days; found after the fact, 12 days)",
     "delta": lambda r: 0.0, "gate": lambda r: (not is_stock(r)) or not _chop(r, 0.1)},
    {"name": "dead_zone_0_2_no_chop", "proposed": "2026-12-15",
     "desc": "both ideas together: NIFTY at least 0.2% away from flat in the trade's direction AND no whipsaw so far today (replay 12 days: 27 alerts)",
     "delta": lambda r: 0.0, "lifts_nifty_gate": True,
     "gate": lambda r: (not is_stock(r)) or r.get("nifty_chg_pct") is None or (not _chop(r, 0.1) and (
         (r["nifty_chg_pct"] >= 0.2) if r.get("option_type") == "CE" else (r["nifty_chg_pct"] <= -0.2)))},
    {"name": "package_final_22dec", "proposed": "2026-12-22",
     "desc": "the recommended package after the 22 Dec full search: score 65 before 11:00 (early_threshold_65) + stock volume ratio 0.8-10x + no alert from 13:30 + option premium at least Rs 5 + a stock put needs NIFTY at -0.5% or lower. Replay 26 Nov-22 Dec on the live gates: 35 alerts, 66% reached T1, 9% stopped, Plan B +Rs 41,360 before charges (7.3% of invested) vs live 87 alerts +Rs 12,189 (1.0%); worst week +4,785 vs -19,150; chosen after seeing the days, judge on new days",
     "delta": lambda r: 5.0 if (is_stock(r) and (r.get("entry_clock") or "") < "11:00") else 0.0,
     "gate": lambda r: (_clock(r) < "13:30") and ((not is_stock(r)) or (
         0.8 <= (r.get("volume_ratio") or 0) <= 10 and (r.get("entry") or 0) >= 5
         and (r.get("option_type") != "PE" or (r.get("nifty_chg_pct") is not None and r["nifty_chg_pct"] <= -0.5))))},
    {"name": "package_22dec", "proposed": "2026-12-22",
     "desc": "the combined package for the 24 Dec meeting: score 65 before 11:00 (early_threshold_65) + stock volume ratio between 0.8 and 10 (quality_vol_08 + stale_volume_block_10) + no alert at or after 13:00. Replay 26 Nov-22 Dec on top of the live gates: 56 alerts, 60% reached T1, Plan A +42,049 (2.7% of invested) vs live 90 alerts, +16,702 (0.7%); built after seeing the days, judge on new days",
     "delta": lambda r: 5.0 if (r.get("entry_clock") or "") < "11:00" else 0.0,
     "gate": lambda r: (_clock(r) < "13:00") and ((not is_stock(r)) or (0.8 <= (r.get("volume_ratio") or 0) <= 10))},
    {"name": "stale_volume_block_10", "proposed": "2026-12-22",
     "desc": "no stock alert when the volume ratio is above 10x the 20-day average (a 32x reading 9 minutes after the open on 21 Dec, ADANIENT, was almost certainly a stale or cached volume figure; only 2 rows in 17 days ever read above 10x)",
     "delta": lambda r: 0.0, "gate": lambda r: (not is_stock(r)) or (r.get("volume_ratio") or 0) <= 10},
    {"name": "stale_volume_neutral_10", "proposed": "2026-12-22",
     "desc": "when the volume ratio is above 10x the volume part of the score is replaced by a neutral 40 (instead of 100); the trade can still alert if it clears 70 without that volume credit",
     "delta": lambda r: (-0.20 * (100.0 - 40.0)) if (is_stock(r) and (r.get("volume_ratio") or 0) > 10) else 0.0,
     "gate": lambda r: True},
    {"name": "quality_vol_08", "proposed": "2026-12-18",
     "desc": "stock alerts need volume_ratio >= 0.8 (alerts with weak volume reached T1 24% in both halves of the data, avg return -6%)",
     "delta": lambda r: 0.0, "gate": lambda r: (not is_stock(r)) or (r.get("volume_ratio") or 0) >= 0.8},
    {"name": "quality_vol_no_short_buildup", "proposed": "2026-12-18",
     "desc": "volume_ratio >= 0.8 AND open interest not 'short buildup' (nearly all put alerts: short-buildup alerts reached T1 21% vs calls with long buildup 39%; replay 18 Dec: 36 alerts, T1 64%)",
     "delta": lambda r: 0.0, "gate": lambda r: (not is_stock(r)) or ((r.get("volume_ratio") or 0) >= 0.8 and r.get("oi_signal") != "short_buildup")},
    {"name": "quality_vol_morning_calls_or_strong_put", "proposed": "2026-12-18",
     "desc": "the quality filter: volume_ratio >= 0.8, entry before 13:00, and a put only when NIFTY is at least 0.5% down (calls need the live NIFTY +0.2% rule). Replay 26 Nov-18 Dec: about 30 alerts, T1 67%, profit 6% of invested vs 1.6% live; in-sample, judge on new days",
     "delta": lambda r: 0.0,
     "gate": lambda r: (not is_stock(r)) or ((r.get("volume_ratio") or 0) >= 0.8 and _clock(r) < "13:00"
                                              and (r.get("option_type") == "CE" or (r.get("nifty_chg_pct") or 0) <= -0.5))},
    {"name": "strict_gate_no_dead_zone", "proposed": "2026-12-16",
     "desc": "the OLD live gate (strict sign of NIFTY, no dead zone) - kept as a candidate so the lab keeps measuring what the 0.2% dead zone (live from 16 Dec) adds or costs",
     "delta": lambda r: 0.0, "lifts_nifty_gate": True,
     "gate": lambda r: (not is_stock(r)) or r.get("nifty_chg_pct") is None or ((r["nifty_chg_pct"] >= 0) if r.get("option_type") == "CE" else (r["nifty_chg_pct"] <= 0))},
    {"name": "no_chase_10", "proposed": "2026-12-11",
     "desc": "no alert if the same stock and side was already tracked silently earlier today and the alert's premium is 10% or more above that first silent entry (the alert would be chasing a move that already happened: 0 of 4 such alerts reached T1 so far)",
     "delta": lambda r: 0.0, "gate": lambda r: True, "post": lambda rows, idx: _no_chase(rows, idx, 10.0)},
    {"name": "early_threshold_65", "proposed": "2026-12-11",
     "desc": "before 11:00 the alert score is 65 instead of 70 (the silent calls tracked 74 minutes earlier than the alert reached T1 more often); the NIFTY gate still applies; later in the day the score stays 70",
     "delta": lambda r: 5.0 if (r.get("entry_clock") or "") < "11:00" else 0.0, "gate": lambda r: True},
    {"name": "momentum_part_min_60", "proposed": "2026-11-27",
     "desc": "no alert unless the momentum part of the score is at least 60 (a thin daily trend cannot be carried over the line by volume alone); rows without score parts pass",
     "delta": lambda r: 0.0,
     "gate": lambda r: (r.get("score_parts") or {}).get("mom") is None or r["score_parts"]["mom"] >= 60.0},
    {"name": "min_premium_10", "proposed": "2026-11-27",
     "desc": "no alert when the option premium is under Rs 10 (tiny premiums have big relative spreads and a stop worth only a few ticks)",
     "delta": lambda r: 0.0, "gate": lambda r: (r.get("entry") or 0) >= 10.0},
    {"name": "intraday_15m_must_agree", "proposed": "2026-11-27",
     "desc": "no alert unless the stock's 15-minute EMA9 vs EMA20 agrees with the trade (rows without intraday data pass)",
     "delta": lambda r: 0.0,
     "gate": lambda r: (not (r.get("intraday") or {}).get("ema_up_15m") is not None) or
                       (bool(r["intraday"]["ema_up_15m"]) == (r.get("option_type") == "CE"))},
    {"name": "window_0950_1430", "proposed": "2026-11-26",
     "desc": "alerts only between 09:50 and 14:30 (skip the opening half hour and the last stretch)",
     "delta": lambda r: 0.0, "gate": lambda r: "09:50" <= (r.get("entry_clock") or "") < "14:30"},
]

if package_rules.enabled():     # since 28 Dec the package IS the live baseline: its own candidate rows would apply it twice
    CANDIDATES = [c for c in CANDIDATES if not c["name"].startswith("package_")]

PACKAGE_START = "2026-12-28"    # first session under the package (24 Dec meeting)



# ---- data checks -----------------------------------------------------------------------------------------------------
def row_issues(r):
    issues = []
    for f in REQUIRED_FIELDS:
        if r.get(f) is None:
            issues.append(f"missing {f}")
    if r.get("date") in STALE_VOLUME_DATES:
        issues.append("stale volume day")
    if r.get("date") in INCOMPLETE_DAYS:
        issues.append("incomplete day (session cut short)")
    if not r.get("rules_version"):
        issues.append("rows from before rule versioning (score converted)")
    if (r.get("entry") or 0) <= 0:
        issues.append("bad entry price")
    if r.get("minutes_open") is not None and r["minutes_open"] < 10:
        issues.append("open under 10 min (too short to judge)")
    sil = getattr(config, "SILENT_TRACK_UNTIL", None)
    if sil and not r.get("alerted") and (r.get("entry_clock") or "") >= sil and r.get("date", "") >= "2026-11-27":
        issues.append("silent trade after the silent-tracking stop")
    parts = r.get("score_parts")
    if parts and r.get("score") is not None and r.get("rules_version") and r.get("variant") != "index_regime":
        try:
            calc = (screener.W_MOM * parts["mom"] + screener.W_VOL * parts["vol"] + screener.W_OI * parts["oi"]
                    + screener.W_IV * parts["iv"] - parts.get("penalty", 0) + parts.get("bonus", 0))
            if abs(calc - r["score"]) > 0.25:
                issues.append("score does not match its parts")
        except Exception:
            issues.append("score parts unreadable")
    if bool(r.get("win")) != ((r.get("a_pnl") or 0) > 0):
        issues.append("win flag disagrees with P&L")
    return issues


def data_checks(rows):
    """(counter of issues, list of duplicate keys, number of clean rows). 'stale volume day' and 'before versioning' are
    informational (kept out of out-of-sample evidence, not errors)."""
    counts = collections.Counter()
    clean = 0
    for r in rows:
        iss = row_issues(r)
        counts.update(iss)
        if not [i for i in iss if not i.startswith(("stale volume", "rows from before", "open under", "incomplete day"))]:
            clean += 1
    keys = collections.Counter((r.get("date"), r.get("symbol"), r.get("strike"), r.get("option_type"), r.get("entry_clock"),
                                bool(r.get("alerted"))) for r in rows)
    dups = [k for k, n in keys.items() if n > 1]
    if dups:
        counts["duplicate rows"] += len(dups)
    return counts, dups, clean


def usable_for_evidence(r):
    """A row may count as out-of-sample evidence only if its data is clean and its volume factor was live."""
    bad = ("missing", "bad entry", "score does not match", "score parts unreadable", "stale volume", "win flag", "incomplete day")
    return not any(i.startswith(bad) for i in row_issues(r))


# ---- replay ----------------------------------------------------------------------------------------------------------
def _pkg_delta(r):
    """The live package's early threshold as a score bonus (stock rows before 11:00 need 65 instead of 70); 0 when the package is off."""
    if package_rules.enabled() and is_stock(r) and (r.get("entry_clock") or "") < config.EARLY_ALERT_UNTIL:
        return config.ALERT_SCORE - config.EARLY_ALERT_SCORE
    return 0.0


def _pkg_gate(r):
    """The live package's other checks (volume band, premium, put needs NIFTY <= -0.5, 13:30 cutoff); always True when the package is off."""
    if not package_rules.enabled():
        return True
    if config.NO_ALERTS_AFTER and _clock(r) >= config.NO_ALERTS_AFTER:
        return False
    stock = is_stock(r)
    return (package_rules.volume_ok(not stock, r.get("volume_ratio")) and package_rules.premium_ok(not stock, r.get("entry"))
            and package_rules.put_nifty_ok(not stock, r.get("option_type"), r.get("nifty_chg_pct")))


def _alert_set(rows, cand=None):
    """Indexes of the rows that would have alerted under the live rules (cand=None) or live + candidate: the earliest qualifying
    row per (date, symbol), entered before the alert cutoff."""
    cutoff = config.NO_ALERTS_AFTER or "99:99"
    try:
        from strategy import max_cost_per_lot
        cap = max_cost_per_lot()
    except Exception:
        cap = None
    picked = {}
    for i, r in enumerate(rows):
        if r.get("manual") or (r.get("entry_clock") or "") >= cutoff:
            continue
        if cap and (r.get("entry") or 0) * (r.get("lot_size") or 0) > cap * (1 + config.PAPER_SLIPPAGE_PCT / 100.0):
            continue          # the live over-budget rule: a one-lot cost above the cap is never alerted
        score = live_score(r) + _pkg_delta(r) + (cand["delta"](r) if cand else 0.0)
        if score < config.ALERT_SCORE or not _pkg_gate(r) or (cand and not cand["gate"](r)):
            continue
        if moved_pct(r) <= -(getattr(config, "BLOCK_AGAINST_DAY_MOVE_PCT", None) or 1e9):
            continue          # the live rule: no alert while the stock/index moves against the trade today
        if getattr(config, "BLOCK_AGAINST_NIFTY", False) and not (cand and cand.get("lifts_nifty_gate")) and not nifty_agrees(r):
            continue          # the live rule (4 Dec): no stock alert against NIFTY's direction today (strict)
        key = (r.get("date"), r.get("symbol"))
        if key not in picked or (r.get("entry_clock") or "") < (rows[picked[key]].get("entry_clock") or ""):
            picked[key] = i
    out = set(picked.values())
    if cand and cand.get("post"):
        out = cand["post"](rows, out)         # a candidate that needs to look at the other rows of the same stock (e.g. the no-chase test)
    return out


def _pre_package_set(rows):
    """Replay of the rules BEFORE the package (score 70, cutoff 14:45, none of the stock checks) on the same rows."""
    keep = (config.PACKAGE_LIVE, config.NO_ALERTS_AFTER)
    try:
        config.PACKAGE_LIVE, config.NO_ALERTS_AFTER = False, "14:45"
        return _alert_set(rows)
    finally:
        config.PACKAGE_LIVE, config.NO_ALERTS_AFTER = keep


def _no_gates_set(rows):
    """Replay with NO gates at all (score 70, cutoff 14:45, no day-move gate, no NIFTY gate, no dead zone, no package): what the bot would have sent before 7 Dec."""
    names = ("PACKAGE_LIVE", "NO_ALERTS_AFTER", "BLOCK_AGAINST_DAY_MOVE_PCT", "BLOCK_AGAINST_NIFTY")
    keep = {k: getattr(config, k, None) for k in names}
    try:
        config.PACKAGE_LIVE, config.NO_ALERTS_AFTER, config.BLOCK_AGAINST_DAY_MOVE_PCT, config.BLOCK_AGAINST_NIFTY = False, "14:45", None, False
        return _alert_set(rows)
    finally:
        for k, v in keep.items():
            setattr(config, k, v)


def package_saving_lines(rows, journal_dir, day):
    """What the package saved (31 Dec 2026, user request): the same days replayed three ways - live package, the rules before the package (dead zone
    live) and no gates at all - for Today, week/month/year to date, the package era and all history. 'Saved' = package minus the other set, Plan B and Plan A,
    before charges. Replay on every journal row (alerted, silent and package twins), so it can differ a little from the live totals."""
    allrows = [r for r in rows if r.get("date") and not r.get("manual")]
    if journal_dir:
        allrows += [t for t in wr.load(journal_dir, twins=True) if t.get("date")]
    d = _dt.date.fromisoformat(day)
    monday = (d - _dt.timedelta(days=d.weekday())).isoformat()
    periods = [("Today", lambda x: x == day), ("Week to date", lambda x: x >= monday), ("Month to date", lambda x: x[:7] == day[:7]),
               ("Year to date", lambda x: x[:4] == day[:4]), ("Package era (from " + PACKAGE_START + ")", lambda x: x >= PACKAGE_START), ("All history", lambda x: True)]
    L = ["## What the package saved (replay of the same days; before charges)", "",
         "| Period | Package: calls / Plan A / Plan B | Before the package (dead zone, no package): calls / Plan A / Plan B | Saved vs before (A / B) | No gates at all: calls / Plan A / Plan B | Saved vs no gates (A / B) |",
         "|---|---|---|---|---|---|"]
    for name, pred in periods:
        sub = [r for r in allrows if pred(r["date"])]
        if not sub:
            continue
        out = []
        for fn in (_alert_set, _pre_package_set, _no_gates_set):
            rs = [sub[i] for i in fn(sub)]
            out.append((len(rs), sum(r.get("a_pnl") or 0 for r in rs), sum(r.get("b_pnl") or 0 for r in rs)))
        (pn, pa, pb), (on, oa, ob), (gn, ga, gb) = out
        L.append(f"| {name} | {pn} / {money(pa)} / {money(pb)} | {on} / {money(oa)} / {money(ob)} | {money(pa - oa)} / {money(pb - ob)} | "
                 f"{gn} / {money(ga)} / {money(gb)} | {money(pa - ga)} / {money(pb - gb)} |")
    return L + [""]


GATE_LABELS = {"nifty_dead_zone": "NIFTY dead zone (0.2%)", "pkg_volume": "volume band", "pkg_put_nifty": "stock put needs NIFTY <= -0.5%",
               "against_day_move": "against the stock's day move", "pkg_min_premium": "premium under Rs 5", "stale_contract": "stale/thin contract",
               "against_nifty": "against NIFTY"}


def _gate_rows(rows, journal_dir):
    """Silent paper trades of signals a gate blocked (the row carries blocked_by), including the package 'twin' re-signals."""
    allr = [r for r in rows if r.get("date") and not r.get("manual")]
    if journal_dir:
        allr += [t for t in wr.load(journal_dir, twins=True) if t.get("date")]
    return [r for r in allr if r.get("blocked_by") and r.get("variant") not in ("index_trigger", "index_regime")]


def gate_summary(rows, journal_dir, pred):
    """{gate: (n, reached T1, Plan A, Plan B)} over blocked signals whose date passes pred."""
    out = {}
    for r in _gate_rows(rows, journal_dir):
        if not pred(r["date"]):
            continue
        g = out.setdefault(r["blocked_by"], [0, 0, 0.0, 0.0])
        g[0] += 1
        g[1] += 1 if r.get("t1_reached") else 0
        g[2] += r.get("a_pnl") or 0
        g[3] += r.get("b_pnl") or 0
    return out


def _plain(x):
    return f"\u20b9{abs(x):,.0f}"


def _verdict(b):
    return ("IN YOUR FAVOUR - saved " + _plain(b) + " of losses") if b < 0 else (("AGAINST YOU - cost " + _plain(b) + " of profit") if b > 0 else "neutral")


def gate_lines(rows, day, journal_dir=None, html=False):
    """Bullets: each blocked signal of the day with the gate and what it would have done, then per-gate totals (today and since the package)."""
    bold = (lambda t: f"<b>{t}</b>") if html else (lambda t: f"**{t}**")
    esc = (lambda t: t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")) if html else (lambda t: t)
    today = [r for r in _gate_rows(rows, journal_dir) if r["date"] == day]
    L = [bold("Gates: what each blocked signal would have done (replay of its silent paper trade, before charges)")]
    if not today:
        L.append("- No signal that would have alerted was blocked today.")
    shown = sorted(today, key=lambda x: x.get("entry_clock") or "")
    if html and len(shown) > 10:          # keep the Telegram message short
        L.append(f"- (showing 10 of {len(shown)} blocked signals; the rest are in the full report)")
        shown = shown[:10]
    for r in shown:
        res = "reached T1" if r.get("t1_reached") else "did not reach T1"
        nc = r.get("nifty_chg_pct")
        nif = "" if nc is None else f" (NIFTY {nc:+.2f}%)"
        L.append(esc(f"- {r['symbol']} {r['option_type']} {r.get('entry_clock', '')} (score {r.get('score', 0):.0f}): blocked by {GATE_LABELS.get(r['blocked_by'], r['blocked_by'])}"
                 f"{nif} - {res}, "
                 f"{'it would have made ' if (r.get('a_pnl') or 0) >= 0 else 'it would have lost '}{_plain(r.get('a_pnl') or 0)} Plan A / {_plain(r.get('b_pnl') or 0)} Plan B"))
    def block(title, pred):
        g = gate_summary(rows, journal_dir, pred)
        if not g:
            return []
        out = [bold(title)]
        for k, (n, t1, a, b) in sorted(g.items(), key=lambda kv: -kv[1][0]):
            out.append(esc(f"- {GATE_LABELS.get(k, k)}: blocked {n}, {t1} would have reached T1, Plan A {money(a)} / Plan B {money(b)} = {_verdict(b)}"))
        top = max(g.items(), key=lambda kv: kv[1][0])
        tot_a, tot_b = sum(v[2] for v in g.values()), sum(v[3] for v in g.values())
        out.append(esc(f"- Blocked the most: {GATE_LABELS.get(top[0], top[0])} ({top[1][0]}). All gates together: Plan A {money(tot_a)} / Plan B {money(tot_b)} = {_verdict(tot_b)}"))
        return out
    L += block("Gate totals today", lambda d: d == day)
    L += block("Gate totals since the package (28 Dec)", lambda d: d >= PACKAGE_START)
    return L


def package_check_lines(rows, journal_dir=None):
    """The agreed 10-session check of the package: live (package) alerts against what the rules before it would have sent on the same days.
    Success = Plan B net of charges above the pre-package replay, return on invested >= 3%, T1 rate >= 50%; revisit if Plan B is more than
    Rs 3,000 below the replay or two weeks lose. Only sessions from PACKAGE_START count."""
    days = sorted({r["date"] for r in rows if r.get("date", "") >= PACKAGE_START and not r.get("manual")})
    L = ["## Package check (since " + PACKAGE_START + "): live package vs the rules before it (replay, same days)", ""]
    if not days:
        return L + ["- No session under the package yet.", ""]
    sub = [r for r in rows if r.get("date", "") >= PACKAGE_START]
    if journal_dir:       # the silent 'twin' trades (a package-blocked re-signal the old rules would have alerted) - they only widen the replay
        sub += [t for t in wr.load(journal_dir, twins=True) if t.get("date", "") >= PACKAGE_START]
    sets = (("Live (package)", _alert_set(sub)), ("Before the package (replay)", _pre_package_set(sub)))
    L += [f"Sessions so far: {len(days)} of 10.", "",
          "| | Calls | Hit target (T1+) | Stop loss / loss | Profit A (winners) | Loss A (losers) | Plan A net | Plan B net | Plan B return | Plan B after est. charges |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    res = {}
    for name, idx in sets:
        rs = [sub[i] for i in idx]
        n = len(rs)
        t1 = sum(1 for r in rs if r.get("t1_reached"))
        lost = sum(1 for r in rs if (r.get("a_pnl") or 0) < 0)
        a, b = sum(r.get("a_pnl") or 0 for r in rs), sum(r.get("b_pnl") or 0 for r in rs)
        gp = sum(r.get("a_pnl") or 0 for r in rs if (r.get("a_pnl") or 0) > 0)
        gl = sum(r.get("a_pnl") or 0 for r in rs if (r.get("a_pnl") or 0) < 0)
        cb = sum(r.get("b_capital") or 0 for r in rs)
        ch = sum(r.get("est_charges_b") or 80 for r in rs)
        res[name] = (n, t1, b - ch, 100 * b / cb if cb else 0.0)
        L.append(f"| {name} | {n} | {t1} ({100 * t1 / n:.0f}%) | {lost} | {money(gp)} | {money(gl)} | {money(a)} | {money(b)} | {100 * b / cb if cb else 0:+.1f}% | {money(b - ch)} |" if n else f"| {name} | 0 | - | - | - | - | - | - | - | - |")
    live, old = res["Live (package)"], res["Before the package (replay)"]
    if live[0]:
        ok = [("Plan B after charges above the replay", live[2] >= old[2]), ("Plan B return >= 3%", live[3] >= 3.0), ("T1 rate >= 50%", live[1] / live[0] >= 0.5),
              ("not more than Rs 3,000 below the replay", live[2] >= old[2] - 3000)]
        L += ["", "Criteria so far: " + "; ".join(f"{k}: {'yes' if v else 'NO'}" for k, v in ok) + "."]
    return L + [""]


def next_expiry_lines(rows, journal_dir):
    """Silent next-month test (28 Dec 2026, data only): near-expiry signals that were also paper-traded on next month's contract.
    Each is shown next to the same signal on the nearest (expiring) contract - the row the bot actually tracked for that stock that day."""
    L = ["## Next-expiry test (silent, data only): next month's contract vs the expiring one on the same signal", ""]
    nx = wr.load(journal_dir, next_expiry=True) if journal_dir else []
    if not nx:
        return L + ["- No near-expiry signal has been paper-traded on next month's contract yet.", ""]
    L += ["| Date | Stock | Side | Expiring: entry | result | Plan A | Next month: entry | result | Plan A | cost/lot | over budget |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    tot = {"n": 0, "t1n": 0, "t1o": 0, "an": 0.0, "ao": 0.0}
    for t in sorted(nx, key=lambda x: (x["date"], x.get("entry_clock") or "")):
        near = [r for r in rows if r.get("date") == t["date"] and r.get("symbol") == t["symbol"] and r.get("option_type") == t["option_type"]]
        o = min(near, key=lambda x: x.get("entry_clock") or "") if near else None
        res = lambda x: ("T1+" if x.get("t1_reached") else "stop/none") if x else "-"
        lot = (t.get("entry") or 0) * (t.get("lot_size") or 0)
        L.append(f"| {t['date']} | {t['symbol']} | {t['option_type']} | {(o or {}).get('entry', '-')} | {res(o)} | {money((o or {}).get('a_pnl') or 0)} | {t.get('entry')} | {res(t)} | {money(t.get('a_pnl') or 0)} | Rs {lot:,.0f} | {'yes' if lot > 20000 else 'no'} |")
        tot["n"] += 1
        tot["t1n"] += 1 if t.get("t1_reached") else 0
        tot["t1o"] += 1 if (o and o.get("t1_reached")) else 0
        tot["an"] += t.get("a_pnl") or 0
        tot["ao"] += (o or {}).get("a_pnl") or 0
    L += ["", f"Totals: {tot['n']} signals; expiring contract {tot['t1o']} reached T1, Plan A {money(tot['ao'])}; next month {tot['t1n']} reached T1, Plan A {money(tot['an'])}. Judge at the weekly meeting once there are about 20 samples.", ""]
    return L


def _summ(rows, idx):
    sel = [rows[i] for i in sorted(idx)]
    s = wr.stats(sel)
    return {"n": s["n"], "wins": s["wins"], "t1": sum(1 for r in sel if r.get("t1_reached")), "pnl": s["tot_a"],
            "pnl_b": s["tot_b"], "win_rate": s["win_rate"]}


def compare(rows, cand):
    live, alt = _alert_set(rows), _alert_set(rows, cand)
    dropped, added = live - alt, alt - live
    return {"live": _summ(rows, live), "cand": _summ(rows, alt),
            "dropped_winners": sum(1 for i in dropped if (rows[i].get("a_pnl") or 0) > 0),
            "avoided_losers": sum(1 for i in dropped if (rows[i].get("a_pnl") or 0) <= 0),
            "new_winners": sum(1 for i in added if (rows[i].get("a_pnl") or 0) > 0),
            "new_losers": sum(1 for i in added if (rows[i].get("a_pnl") or 0) <= 0),
            "dropped_names": [f"{rows[i]['symbol']} {money(rows[i].get('a_pnl') or 0)}" for i in sorted(dropped)][:6],
            "added_names": [f"{rows[i]['symbol']} {money(rows[i].get('a_pnl') or 0)}" for i in sorted(added)][:6]}


def money(x):
    return wr.money(x)


def split_samples(rows, proposed):
    ins = [r for r in rows if r.get("date", "") <= proposed]
    oos = [r for r in rows if r.get("date", "") > proposed and usable_for_evidence(r)]
    return ins, oos


# ---- reports -----------------------------------------------------------------------------------------------------------
def _fmt(s):
    return f"{s['n']} alerts, {s['wins']} wins, {s['t1']} reached T1, {money(s['pnl'])}"


def candidates_markdown(rows):
    L = ["## Candidate rules (the live rules do not change until the weekly meeting approves one)", "",
         "Only out-of-sample days (after the candidate was proposed, clean data, live volume) count as evidence.", ""]
    for c in CANDIDATES:
        ins, oos = split_samples(rows, c["proposed"])
        ci, co = compare(ins, c), compare(oos, c)
        L.append(f"### {c['name']} - {c['desc']} (proposed {c['proposed']})")
        L.append(f"- In-sample (shaped by these days, do not trust): live {_fmt(ci['live'])}; with the rule {_fmt(ci['cand'])}.")
        L.append(f"- **Out-of-sample:** live {_fmt(co['live'])}; with the rule {_fmt(co['cand'])}.")
        L.append(f"- Trade-off out-of-sample: drops {co['dropped_winners']} winner(s), avoids {co['avoided_losers']} loser(s), "
                 f"adds {co['new_winners']} winner(s) and {co['new_losers']} loser(s).")
        if co["live"]["n"] < MIN_OOS_ALERTS and co["cand"]["n"] < MIN_OOS_ALERTS:
            L.append(f"- Verdict: **too early** ({max(co['live']['n'], co['cand']['n'])} out-of-sample alerts; "
                     f"need about {MIN_OOS_ALERTS}).")
        else:
            better = co["cand"]["pnl"] - co["live"]["pnl"]
            L.append(f"- Verdict: {'better' if better > 0 else 'worse'} by {money(better)} out-of-sample; "
                     f"check the trade-off line before approving. One change per week.")
        L.append("")
    return L


def winners_vs_losers(rows):
    """What did the trades that reached Target 1 have that the others did not (one day: a hypothesis, not a rule)."""
    won = [r for r in rows if r.get("t1_reached")]
    rest = [r for r in rows if not r.get("t1_reached")]
    if not won:
        return ["- No trade reached Target 1 today."]
    feats = [("move 2%+ in the trade's direction", lambda r: moved_pct(r) >= 2.0),
             ("open interest agrees", oi_aligned), ("open interest against", oi_against),
             ("trend stretched", stretched), ("entered before 10:30", lambda r: (r.get("entry_clock") or "") < "10:30"),
             ("entered after 13:30", lambda r: (r.get("entry_clock") or "") >= "13:30")]
    L = [f"- {len(won)} of {len(rows)} trades reached Target 1: " + ", ".join(f"{r['symbol']} ({money(r.get('a_pnl') or 0)})" for r in won[:8]) + "."]
    for name, fn in feats:
        a, b = sum(1 for r in won if fn(r)), sum(1 for r in rest if fn(r))
        L.append(f"  - {name}: {a}/{len(won)} winners vs {b}/{len(rest)} others")
    return L


def regime_summary(rows, day, journal_dir=None):
    """Lines about the silent intraday index-regime test: the silent trades it opened and when each index first turned bullish/bearish."""
    L = []
    rt = [r for r in rows if r.get("variant") == "index_regime" and r.get("date") == day]
    daily = [r for r in rows if r.get("is_index") and r.get("variant") != "index_regime" and r.get("date") == day]
    if rt:
        for d, label in (("PE", "bearish regime (puts)"), ("CE", "bullish regime (calls)")):
            x = [r for r in rt if r.get("option_type") == d]
            if x:
                sm = wr.stats(x)
                L.append(f"- Silent {label}: {sm['n']} trades, {sm['wins']} wins, {sum(1 for r in x if r.get('t1_reached'))} reached T1, {money(sm['tot_a'])}.")
    else:
        L.append("- No silent regime trade closed today.")
    if daily:
        sm = wr.stats(daily)
        L.append(f"- For comparison, index trades from the daily-trend signal today: {sm['n']} trades, {sm['wins']} wins, {money(sm['tot_a'])}.")
    path = os.path.join(journal_dir or "", f"regime-{day}.jsonl")
    if journal_dir and os.path.exists(path):
        import json as _json
        first = {}
        counts = collections.defaultdict(collections.Counter)
        for line in open(path, encoding="utf-8"):
            try:
                x = _json.loads(line)
            except ValueError:
                continue
            counts[x["symbol"]][x["state"]] += 1
            if x["state"] != "NEUTRAL" and (x["symbol"], x["state"]) not in first:
                first[(x["symbol"], x["state"])] = x["time"][:5]
        for sym, c in counts.items():
            L.append(f"- {sym}: readings {dict(c)}; first BEARISH {first.get((sym, 'BEARISH'), '-')}, first BULLISH {first.get((sym, 'BULLISH'), '-')}.")
    return L


def daily_markdown(rows, day, journal_dir=None):
    today = [r for r in rows if r.get("date") == day]
    counts, dups, clean = data_checks(rows)
    L = [f"# Rule lab - {day}", "", f"Live rules: {config.RULES_VERSION}. Trades in the journal today: {len(today)}.", "",
         "## Data checks (all history)", ""]
    L.append(f"- Rows: {len(rows)}; clean rows: {clean}.")
    if counts:
        for k, n in counts.most_common():
            L.append(f"  - {k}: {n}")
    else:
        L.append("  - no issues found")
    L.append("")
    live = _alert_set(today)
    L += ["## Today under the live rules (replay)", "",
          f"- Would alert: {_fmt(_summ(today, live))}.",
          f"- Silent/other trades: {len(today) - len(live)}; reached T1 overall: {sum(1 for r in today if r.get('t1_reached'))}.", "",
          "## What today's Target 1 trades had (hypothesis only)", ""] + winners_vs_losers(today) + [""]
    L += package_check_lines(rows, journal_dir)
    L += package_saving_lines(rows, journal_dir, day)
    L += gate_lines(rows, day, journal_dir) + [""]
    L += next_expiry_lines(rows, journal_dir)
    L += ["## Silent intraday index regime test (no alerts; compare with the daily-trend signal)", ""] + regime_summary(rows, day, journal_dir) + [""]
    try:
        import change_review
        L += change_review.markdown(rows) + change_review.real_money_checklist(rows) + change_review.trailing_last_lot(journal_dir, day, rows)
        L += change_review.index_trigger_table(wr.load(journal_dir, triggers=True))
        L += change_review.day_limit_log_table(journal_dir)
        L += change_review.score_trail_table(journal_dir)
        L += change_review.rr_grid_table([rows[i] for i in _alert_set(rows)], journal_dir)
        pkg = next((c for c in CANDIDATES if c["name"] == "package_final_22dec"), None)
        if pkg:
            L += change_review.rr_grid_table([rows[i] for i in _alert_set(rows, pkg)], journal_dir,
                                             "## Risk/reward grid on the package_final_22dec alerts (replay only; early 65 + volume 0.8-10x + no alerts from 13:30 + premium >= 5 + puts need NIFTY <= -0.5%)")
    except Exception as exc:
        L += [f"(release comparison unavailable: {exc})", ""]
    L += ["## Candidate rules tonight (replay on today's trades)", ""]
    for c in CANDIDATES:
        cmp_ = compare(today, c)
        tag = "in-sample" if day <= c["proposed"] else "out-of-sample"
        L.append(f"- **{c['name']}** ({tag}): {_fmt(cmp_['cand'])} vs live {_fmt(cmp_['live'])}; "
                 f"drops {cmp_['dropped_names'] or 'none'} ({cmp_['dropped_winners']} winner(s), {cmp_['avoided_losers']} loser(s)); "
                 f"adds {cmp_['added_names'] or 'none'}.")
    L.append("")
    return "\n".join(L)


def telegram_note(rows, day, journal_dir=None):
    today = [r for r in rows if r.get("date") == day]
    live = _summ(today, _alert_set(today))
    counts, _, clean = data_checks(rows)
    issues = sum(n for k, n in counts.items() if not k.startswith(("stale volume", "rows from before", "open under", "incomplete day")))
    lines = [f"\U0001F9EA <b>Nightly learning {day}</b>",
             f"Live rules {config.RULES_VERSION}: {live['n']} alerts, {live['wins']} wins, {live['t1']} reached T1, {money(live['pnl'])} (replay).",
             f"Silent/other trades: {len(today) - live['n']}; reached T1 overall: {sum(1 for r in today if r.get('t1_reached'))}."]
    best = None
    for c in CANDIDATES:
        _, oos = split_samples(rows, c["proposed"])
        if not oos:
            continue
        co = compare(oos, c)
        gain = co["cand"]["pnl"] - co["live"]["pnl"]
        if best is None or gain > best[1]:
            best = (c["name"], gain, co)
    if best:
        enough = max(best[2]["cand"]["n"], best[2]["live"]["n"]) >= MIN_OOS_ALERTS
        lines.append(f"Out-of-sample so far, best candidate: {best[0]} ({money(best[1])} vs live, "
                     f"{best[2]['cand']['n']} alerts) - "
                     f"{'enough data to discuss' if enough else 'too early to decide'}; the weekly meeting reviews it.")
    else:
        lines.append("No out-of-sample days yet - candidates start counting from the next clean day.")
    try:
        reg = regime_summary(rows, day, journal_dir)
        flips = [l[2:] for l in reg if "first BEARISH" in l][:3]
        silent = [l[2:] for l in reg if l.startswith("- Silent")]
        if silent or flips:
            lines.append("Index regime (silent test, no alerts): " + " ".join(silent + flips))
    except Exception:
        pass
    try:
        lines += [""] + gate_lines(rows, day, journal_dir, html=True)
    except Exception as exc:
        print(f"[rule_lab] gate lines skipped: {exc}")
    lines.append(f"Data checks: {issues} issue(s), {clean} of {len(rows)} rows clean. Full report: journal/lab/ on the journal-data branch.")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--journal-dir", default="journal")
    ap.add_argument("--date", default=None)
    ap.add_argument("--telegram", action="store_true")
    args = ap.parse_args()
    rows = wr.load(args.journal_dir)
    load_nifty_paths(args.journal_dir)
    if not rows:
        print("[rule_lab] the journal is empty - nothing to learn from yet.")
        return 0
    day = args.date or max(r.get("date", "") for r in rows)
    out = os.path.join(args.journal_dir, "lab")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, f"{day}.md"), "w") as fh:
        fh.write(daily_markdown(rows, day, args.journal_dir))
    with open(os.path.join(out, "candidates.md"), "w") as fh:
        fh.write("\n".join(["# Rule lab - candidates (cumulative)", ""] + candidates_markdown(rows)))
    print(f"[rule_lab] wrote {out}/{day}.md and candidates.md ({len(rows)} trades)")
    if args.telegram and getattr(config, "NIGHTLY_LEARNING_TELEGRAM", True):
        from telegram_notifier import send_telegram_message
        send_telegram_message(telegram_note(rows, day, args.journal_dir))
    return 0


if __name__ == "__main__":
    sys.exit(main())
