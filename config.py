"""
config.py
---------
All tunable settings for the bot live here. Change numbers, not logic, when
you want to adjust risk or behaviour.
"""

# ---------------------------------------------------------------------------
# UNIVERSE
# ---------------------------------------------------------------------------
# Starter list of liquid NSE F&O underlyings. NSE revises the official F&O
# list quarterly (stocks get added/removed based on turnover & MWPL rules).
# Before going live, refresh this from the official list:
# https://archives.nseindia.com/content/fo/fo_mktlots.csv
INDEX_UNIVERSE = ["NIFTY", "BANKNIFTY", "FINNIFTY"]

# With the Angel One feed, the stock list below is only a "must keep" list.
# If AUTO_UNIVERSE is on, the bot also reads the live F&O contract list at the
# start of each day, ranks every F&O stock by how much money is parked in its
# near-the-money options (open interest value) and scans the top
# AUTO_UNIVERSE_MAX_STOCKS, plus everything in STOCK_UNIVERSE that still has
# live options. Wider coverage = a longer scan cycle (each ~40 option contracts
# cost one API call), so keep the number moderate.
AUTO_UNIVERSE = True
AUTO_UNIVERSE_CORE_STOCKS = 120  # core tier: the top 120 F&O stocks by open interest value (+ the curated list), scanned at full speed every scan
AUTO_UNIVERSE_MAX_STOCKS = 250   # all F&O stocks (218 on 1 Dec 2026). The ones beyond the core (the "extra tier", e.g. GVT&D, missed on 1 Dec)
                                 # are scanned too, but their option chains are downloaded in rotation (EXTRA_CHAIN_ROTATION) and their daily
                                 # history loads in the background, so the core scan does not get slower.
EXTRA_CHAIN_ROTATION = 3         # extra tier: each symbol's option chain is checked every 3rd scan (about every 3 minutes)

# Implied volatility needs one extra API call per symbol (every 5 min). It is
# currently a 10% score input that comes out the same for almost every symbol
# (it is compared against the same option chain it came from), so it is OFF by
# default - scores are unchanged, scans are much faster. Turn on to experiment.
FETCH_IV = False

STOCK_UNIVERSE = [
    "RELIANCE", "HDFCBANK", "ICICIBANK", "INFY", "TCS", "SBIN", "AXISBANK",
    "KOTAKBANK", "LT", "ITC", "BHARTIARTL", "MARUTI",
    # "TATAMOTORS" removed 2026-07 - Tata Motors demerged (Oct/Nov 2025) into
    # TMCV (commercial vehicles) and Tata Motors Passenger Vehicles Ltd;
    # confirm the correct current F&O symbol before re-adding.
    "TATASTEEL", "HINDUNILVR", "BAJFINANCE", "SUNPHARMA", "TITAN",
    "ADANIENT", "ADANIPORTS", "ULTRACEMCO", "ASIANPAINT", "WIPRO",
    "ONGC", "NTPC", "POWERGRID", "COALINDIA", "JSWSTEEL", "HCLTECH",
    "BAJAJFINSV", "M&M", "TECHM", "HINDALCO", "DRREDDY", "CIPLA",
    "EICHERMOT", "GRASIM", "BPCL", "SBILIFE", "HDFCLIFE", "DIVISLAB",
]

# ---------------------------------------------------------------------------
# TRADING STYLE (intraday, weekly-expiry options)
# ---------------------------------------------------------------------------
TRADE_STYLE = "INTRADAY"          # this bot is scoped to same-day setups
PREFERRED_EXPIRY = "NEAREST_WEEKLY"

# Strike selection relative to spot: 0 = ATM, 1 = one strike OTM, -1 = one ITM
STRIKE_OFFSET = 0

# ---------------------------------------------------------------------------
# SCREENER THRESHOLDS
# ---------------------------------------------------------------------------
MIN_VOLUME_SPIKE_RATIO = 1.5     # today's volume vs 20-day average
RSI_BULLISH_MIN = 55
RSI_BEARISH_MAX = 45
MIN_OI_CHANGE_PCT = 8.0          # % OI change to count as "buildup"
IV_PERCENTILE_LOOKBACK_DAYS = 252

TOP_N_SIGNALS_PER_DAY = 5        # (legacy default used by rank_universe; the real limits are the settings below)
ALERT_SCORE = 70.0               # a Telegram ENTRY ALERT is sent for every signal scoring at least this
SHADOW_TRACK_LOWER_BAND = True   # signals between MIN_SIGNAL_SCORE and ALERT_SCORE send NO alert, but are paper-traded
                                 # silently and written to the journal, so the weekly review can tell whether the
                                 # lower band really is worse (and the alert score can be set from data, not a guess)
NO_ALERTS_AFTER = "13:30"        # no entry alerts or heads-ups from this IST time on (24 Dec 2026 meeting: the package moved it from 14:45 to 13:30)
                                 # before the 15:10 square-off. Signals after it are tracked silently (journal only).
                                 # None = no cutoff.
MAX_ALERTS_PER_SCAN = 2          # at most this many new alerts per scan, best score first. Others are NOT lost:
                                 # if they still qualify they alert in the next scan, a minute or two later
MAX_ALERTS_PER_DAY = None        # optional hard limit on alerts per day (None = no limit)
MAX_COST_PER_LOT = 35000         # skip signals whose contract costs more than this for ONE lot (the loss cap below is usually the tighter limit)
                                 # (premium x lot size). Matches a small account: Rs1 lakh = ~3 such trades.
                                 # None = no budget filter. Skipped signals are counted in the daily summary.
MIN_SIGNAL_SCORE = 60.0          # floor for any signal at all: 60-69.9 are tracked SILENTLY (journal only; heads-ups still need 65+).
                                 # Lowered from 65 on 26 Nov 2026 so the nightly rule lab can test rules that lift a 61-64 signal into the alert range.
                                  # (old comment follows) quality floor - below this, don't surface it
                                  # at all rather than filling out the count.
                                  # Some days will genuinely have 0-2 signals.
                                  # Raised from 65 -> 70 on 2026-07-08 for fewer,
                                  # more selective signals. NOTE: this is still not
                                  # a win-rate guarantee - a higher score means more
                                  # technical conditions lined up, not a higher
                                  # probability of avoiding the stoploss. Raise
                                  # further if you want fewer (noisier->cleaner)
                                  # ideas; lower it if you want more of them.

WATCHLIST_MIN_SCORE = 65.0       # symbols scoring in [WATCHLIST_MIN_SCORE, ALERT_SCORE)
                                  # get a lighter-weight "building setup, consider
                                  # watching this" alert instead of a full buy signal.
                                  # Raised from 50 -> 60 on 2026-07-08 (buy threshold is
                                  # 70) - a deliberate middle ground: tight enough to cut
                                  # most of the earliest, least-reliable false starts,
                                  # loose enough to still usually give a few real minutes
                                  # of lead time before a signal fires (a band this close
                                  # to the threshold, e.g. 65-68, mostly collapses the
                                  # watchlist and buy alerts into near-simultaneous
                                  # messages, which defeats the point of a heads-up).
                                  # Since scans repeat every MONITOR_INTERVAL_SECONDS,
                                  # something that shows up here now and crosses
                                  # MIN_SIGNAL_SCORE next cycle gives you a natural
                                  # few-minutes' heads up - not a guaranteed/precisely
                                  # timed warning, just how the scan cadence plays out.

WATCHLIST_MAX_PER_SCAN = 3       # cap how many watchlist alerts fire in a single scan
                                  # cycle, highest score first - since the bar for this
                                  # tier is deliberately low, many symbols can qualify
                                  # in the same cycle, and without a cap you'd get a
                                  # burst of separate Telegram messages all at once.
                                  # Candidates bumped by the cap aren't blocked forever -
                                  # they're simply reconsidered on the next scan.

# ---------------------------------------------------------------------------
# RISK / TARGETS / STOPLOSS (on the OPTION PREMIUM, not the underlying)
# ---------------------------------------------------------------------------
# Three staggered profit levels instead of one -- book partial quantity at
# each so you lock in gains progressively rather than all-or-nothing.
TARGET_PCT_T1 = 15.0               # book 40% of the position here
TARGET_PCT_T2 = 30.0               # book another 30% here
TARGET_PCT_T3 = 50.0               # let the last 30% run to here (or SL/time-exit)
# How a trade is built depends on what it is on:
#   INDEXES (NIFTY, BANKNIFTY, FINNIFTY): 3 lots, 3 targets - sell 1 lot at T1, 1 at T2, 1 at T3.
#   STOCKS:                               2 lots, 2 targets - sell 1 lot at T1, 1 at T2, then the trade is done.
# After T1 the stoploss on the rest moves to cost; for index trades, after T2 it trails up to the T1 price.
# (Set a LOTS_* value to None to size by the risk rule below instead.)
LOTS_PER_TRADE_INDEX = 3
TARGETS_INDEX = 3
LOTS_PER_TRADE_STOCK = 2
TARGETS_STOCK = 2
TRAIL_SL_TO_T1_AFTER_T2 = True     # once Target 2 is hit, move the stoploss up to the Target 1 price

TARGET_PCT = TARGET_PCT_T2         # kept for backward compatibility / backtest.py
STOPLOSS_PCT = 18.0                # cut the whole remaining position at -18%
MAX_CAPITAL_PER_TRADE_PCT = 5.0    # % of paper/live capital risked per trade
MAX_TRADES_PER_DAY = 3             # max open paper positions at once (ignored while
                                   # PAPER_TRACK_ALL_SIGNALS is True)
ONE_ALERT_PER_UNDERLYING_PER_DAY = True   # once a stock/index has produced an entry alert today, send NO
                                   # further alert or watch message on it for the rest of the day - whether
                                   # that trade hit its targets, hit the stoploss, or is still open; CE or PE,
                                   # any strike. (Trades you add with /add count as that stock's alert.)
# Second (and later) alerts on the same stock/index the same day - allowed only when ALL of these hold:
#   - the previous call on it is CLOSED (never while it is still open),
#   - the new signal's score is ABOVE REALERT_MIN_SCORE,
#   - if a previous call was a PROFIT (reached Target 1, or closed in the green at the square-off), the new call
#     must be at a DIFFERENT strike from every profitable call that day; after a LOSS the same strike is fine.
# STOCKS get no repeat at all (one alert per stock per day); INDEXES may repeat under the rules below. CE and PE alike.
REALERT_MIN_SCORE = 80.0           # STOCKS: a repeat alert needs a score ABOVE this
REALERT_MAX_PER_DAY = 0            # STOCKS: extra alerts per stock per day. 0 = ONE alert per stock per day, whether it ended in profit or loss
                                   # (Ajith, 26 Nov 2026). None = no limit; N = N extra alerts (each also needs a score above REALERT_MIN_SCORE).
# INDEXES (NIFTY, BANKNIFTY, FINNIFTY) follow their own repeat rule (26 Nov 2026): the normal alert score is enough, but the
# earlier call must be closed AND REALERT_GAP_MINUTES_INDEX minutes must have passed since it closed, and at most
# REALERT_MAX_PER_DAY_INDEX alerts per index per day in total. The strike rule below still applies.
REALERT_MIN_SCORE_INDEX = None     # None = the normal ALERT_SCORE is enough
REALERT_GAP_MINUTES_INDEX = 30
REALERT_MAX_PER_DAY_INDEX = 3
PAPER_TRACK_ALL_SIGNALS = True     # paper-trade EVERY alert the bot sends, so paper_trades.csv
                                   # and /trades match your alerts one-to-one. No cap on open
                                   # positions, and if one lot is bigger than the 5%-risk rule
                                   # allows it is still tracked as 1 lot (marked "oversize").
                                   # Set False for a strict, capital-limited simulation.
FORCE_EXIT_TIME = "15:10"          # square off every open (paper) trade at this IST time - nothing is carried overnight.
                                   # The session itself ends at 15:12 (SESSION_END): GitHub caps a job at 6 hours.

# How long before FORCE_EXIT_TIME to send an end-of-day check-in for any
# still-open position: current P&L if closed now, plus a reminder that
# auto square-off happens at FORCE_EXIT_TIME unless you reply
# "hold SYMBOL" on Telegram. Holding resets back to the default (auto
# square-off) every new trading day - it's a same-day-only override, not a
# standing instruction to carry positions indefinitely.
EOD_WARNING_MINUTES_BEFORE_CLOSE = 15

# ---------------------------------------------------------------------------
# PAPER TRADING
# ---------------------------------------------------------------------------
ACCOUNT_SIZE = 100000.0           # your real account, used only to show "profit as % of the account" in summaries
PAPER_STARTING_CAPITAL = 1000000.0   # 3 lots of an index option can cost ~Rs1.4 lakh each, so the paper account is Rs10 lakh
PAPER_LOG_FILE = "paper_trades.csv"
JOURNAL_DIR = "journal"                   # per-trade journal: daily markdown + trades.jsonl (see journal.py)
PAPER_RESULTS_FILE = "trade_results.csv"   # one row per CLOSED trade: Plan A (3-lot scale-out) vs Plan B (1 lot sold at T1)
FILL_MOVED_STOPS_AT_LEVEL = True  # 17 Dec 2026 (user): a stop that was moved up (cost-to-cost after T1, or Target 1 after T2) sells AT that stop level
                                  # (minus the usual slippage), like a stop order at the broker, instead of at whatever price the next 20-60 s check saw.
                                  # The real price seen and how far below the stop it was are logged (stop_gap_pct, stop_observed_price) so gaps stay visible.
                                  # The original (full) stoploss is unchanged: it still fills at the observed price.
MOVE_SL_TO_COST_AFTER_T1 = True   # once Target 1 is reached, move the stoploss up to the
                                  # entry price ("cost-to-cost") so the rest of the trade
                                  # cannot turn into a big loss. Trade-off: a normal dip
                                  # back to entry now stops you out at ~breakeven instead
                                  # of letting the trade breathe toward T2/T3.
PAPER_SLIPPAGE_PCT = 1.0     # assumed slippage per side (buy above / sell below the
                             # quoted price). Option spreads on NSE can be wider than
                             # this for illiquid strikes, so treat paper results with
                             # this setting as still slightly optimistic.

# ---------------------------------------------------------------------------
# SCHEDULE NOTES
# ---------------------------------------------------------------------------
# NSE cash/F&O market hours: 09:15 - 15:30 IST. Pre-open session 09:00-09:08.
# There is NO live option-chain data at 08:00 -- the exchange is closed.
# Two distinct runs are recommended:
#   08:00  -> PRE-MARKET PREP: previous close technicals + OI buildup +
#             global cues (GIFT Nifty, Dow futures, crude, DXY) -> watchlist
#   09:20  -> LIVE SIGNAL RUN: once live LTP/OI is flowing, confirm bias on
#             the watchlist and emit actual entry/target/SL
PRE_MARKET_RUN_TIME = "08:00"
LIVE_SIGNAL_RUN_TIME = "09:20"

# --mode monitor runs continuously between these two times, then exits for
# the day. It re-scans every MONITOR_INTERVAL_SECONDS and only alerts on
# setups it hasn't already alerted on today (see main.py run_monitor).
# Note: NSE pre-open is 09:00-09:08, continuous matching starts 09:15 - 09:00
# is fine as a "start watching" time, quotes just won't be fully live until 09:15.
MARKET_OPEN_TIME = "09:00"
MARKET_CLOSE_TIME = "15:30"
import os as _os
MONITOR_INTERVAL_SECONDS = int(_os.environ.get("TB_SCAN_INTERVAL", 180))   # env var overrides (GitHub Actions uses 30) # 3 min between scans - tune against your
                                 # broker's rate limits if you widen the universe
QUICK_CHECK_SECONDS = 20   # between full scans, re-price OPEN trades this often (targets/stoploss alerts within ~20s)
STATUS_POLL_INTERVAL_SECONDS = 15   # how often to check Telegram for a "status" ping

# ---------------------------------------------------------------------------
# TELEGRAM ALERTS
# ---------------------------------------------------------------------------
# As of 2026-07-08, credentials live ONLY in environment variables - NOT in
# this file - since this project now lives in a git repo (even a private
# one shouldn't hold a live bot token in its history). Set these on every
# device you run the bot from (on GitHub Actions: repo Secrets, see GITHUB_ACTIONS_DEPLOY.md):
#   TB_TELEGRAM_TOKEN    - your bot's token from @BotFather
#   TB_TELEGRAM_CHAT_ID  - your chat_id (see README "Telegram alerts")
# telegram_notifier._get_credentials() reads these first - config.py's
# values below are just a harmless empty fallback, never the real thing.
TELEGRAM_ENABLED = True
TELEGRAM_BOT_TOKEN = ""   # intentionally blank - set TB_TELEGRAM_TOKEN instead
TELEGRAM_CHAT_ID = ""     # intentionally blank - set TB_TELEGRAM_CHAT_ID instead


# ---------------------------------------------------------------------------
# Volume factor (added 26 Nov 2026)
# ---------------------------------------------------------------------------
# The screener compares today's traded volume with the 20-day average. The bot now uses the LIVE traded volume from the
# quote on every scan (before, it used a daily candle cached for 4 hours, which made morning scores too low and caused a
# burst of alerts when the cache refreshed).
# Optional (OFF by default): compare with the volume that is usual BY THIS TIME OF DAY instead of a full day's average,
# so morning and afternoon signals are treated fairly. Turn on only after reviewing the journal.
VOLUME_TIME_ADJUST = False
# Share of a normal day's volume traded by each IST time (approximate NSE profile, used when VOLUME_TIME_ADJUST is on).
VOLUME_DAY_PROFILE = [("09:15", 0.00), ("09:30", 0.12), ("10:15", 0.25), ("11:15", 0.38), ("12:15", 0.50),
                      ("13:15", 0.60), ("14:15", 0.72), ("15:00", 0.88), ("15:30", 1.00)]
VOLUME_PROFILE_MIN_SHARE = 0.10    # never divide by less than this share (avoids huge ratios in the first minutes)

# ---------------------------------------------------------------------------
# Reasoned strike choice (added 26 Nov 2026)
# ---------------------------------------------------------------------------
# When the at-the-money contract costs more than MAX_COST_PER_LOT, or a repeat call must use a different strike, the bot
# looks along the option chain (ATM +-3 strikes) and picks the strike by reasons - never "any strike that fits the budget":
#   1. cost per lot <= MAX_COST_PER_LOT;  2. delta (estimated from neighbouring strikes) >= STRIKE_MIN_DELTA;
#   3. the underlying move needed for Target 1 <= STRIKE_MAX_MOVE_ATR_FRAC x the average daily range (ATR);
#   4. enough traded volume and open interest (liquidity);  5. not beyond a big opposing open-interest wall;
#   6. of what passes, the one CLOSEST to the money (highest delta). The alert states the reasons.
# CHEAPER_STRIKE_SHADOW: every over-budget signal is paper-traded SILENTLY at the reasoned strike, so the journal shows whether it works.
# CHEAPER_STRIKE_ALERTS: send real alerts for the reasoned strike (OFF until the journal supports it).
CHEAPER_STRIKE_SHADOW = True
CHEAPER_STRIKE_ALERTS = True    # ON from 26 Nov 2026 (Ajith: do not miss a 70+ signal just because ATM costs over the budget)
STRIKE_MIN_DELTA = 0.25
# Never drift far from the at-the-money trade just to get under the budget (Ajith, 26 Nov 2026): at most STRIKE_MAX_STEPS strikes
# away from ATM, and the contract must still behave like the ATM one (its delta at least STRIKE_MIN_DELTA_VS_ATM of ATM's delta).
# If nothing passes, the signal is skipped - that is intended.
STRIKE_MAX_STEPS = 2
STRIKE_MIN_DELTA_VS_ATM = 0.6
STRIKE_MAX_MOVE_ATR_FRAC = 0.35
STRIKE_MIN_VOLUME = 200
STRIKE_MIN_OI = 1000
# LIVE-CONTRACT GUARD (29 Dec 2026 bug fix, after AMBUJACEM 325 PE was alerted at Rs 8.65 while the contract had NOT traded at all that day: volume 0, OI 0,
# spot 2.35 above the strike - the price was a stale last-traded quote). An alert (and a silent paper trade) needs the contract itself to have
# traded today and to have open interest. The signal is logged in blocked-<date>.jsonl as "stale_contract" (no paper trade is opened on a stale price).
# 0 = off. Raise the numbers later if the data (journal fields option_volume / option_oi) shows thin contracts do worse.
ALERT_MIN_CONTRACT_VOLUME = 1
ALERT_MIN_CONTRACT_OI = 1
# 31 Dec 2026 weekly meeting: a contract must also have traded at least this many LOTS today (volume / lot size). RVNL 172.5 PE (30 Dec) had 14 lots and was
# judged not tradable; every other alert of the package era had 161+ lots. 0 = off. Blocked signals are logged as "stale_contract".
ALERT_MIN_CONTRACT_LOTS = 50
STRIKE_OI_WALL_RATIO = 1.5         # an opposing OI "wall" = a strike with at least this x the OI of the candidate

# ---------------------------------------------------------------------------
# Scan speed and timing (added 26 Nov 2026)
# ---------------------------------------------------------------------------
# Most scan time went on downloading option quotes for ~100 symbols every scan (about 90 s per scan, so alerts and heads-ups
# arrived in bursts, minutes after a score crossed its threshold). Two-stage scan: stage 1 prices every symbol (spot + daily
# history, no option chain) and scores it without the option-OI part; stage 2 downloads option chains only for symbols that could
# still reach WATCHLIST_MIN_SCORE once the OI part is added (the OI part can add at most 9 points - see screener.needs_option_chain),
# plus the indexes and anything you hold. The scores of those symbols are identical to a full scan; the rest could not alert
# anyway. Every TWO_STAGE_FULL_EVERY-th scan (and the first of the day) is a full scan.
TWO_STAGE_SCAN = True
TWO_STAGE_FULL_EVERY = 20
# Before 09:20 the bot used to sit idle, then spend ~10 minutes downloading daily history for every symbol during the first scan.
# Now it downloads that history while it waits (from the moment it starts), so the first scan is quick.
PRELOAD_BEFORE_OPEN = True
# The silent INDEX tests (regime readings, index triggers) keep running until this time, whatever NO_ALERTS_AFTER is (they are data only).
INDEX_TEST_UNTIL = "14:45"
# Silent tracking (paper trades below 70 or after the cutoff, journal only) stops at this time: a trade opened with a few minutes
# before the 15:10 square-off teaches nothing.
SILENT_TRACK_UNTIL = "14:55"

# ---------------------------------------------------------------------------
# Score changes learned from the 26 Nov 2026 journal (silent winners TCS and HCLTECH vs the rest) - added 26 Nov evening
# ---------------------------------------------------------------------------
# 1. Open interest must AGREE with the trade. A bullish setup earns the OI points only from call build-up / short covering,
#    a bearish setup only from put build-up / long unwinding; build-up in the opposite direction now scores 45 (neutral-low)
#    instead of 80. (26 Nov: stock trades with OI against them won 1 of 7, -Rs 12,452.)
OI_DIRECTION_AWARE = True
# 2. A stretched trend scores lower: a bullish stock with RSI >= STRETCHED_RSI_HIGH (or a bearish one with RSI <= STRETCHED_RSI_LOW)
#    loses STRETCHED_RSI_PENALTY points. Stocks only: indexes trend differently and the sample is one trade.
#    (26 Nov: stretched stock trades won 3 of 12, -Rs 28,190; not stretched won 5 of 9, +Rs 13,606.)
STRETCHED_RSI_PENALTY = 5.0
STRETCHED_RSI_HIGH = 70
STRETCHED_RSI_LOW = 30
# 3. Continuation bonus: a move of at least CONTINUATION_MIN_MOVE_PCT today IN the trade's direction, with agreeing open-interest
#    build-up and a trend that is not stretched, adds CONTINUATION_BONUS points. (TCS +2.5% and HCLTECH +4.6% both reached Target 1
#    and ran to +21-27%.) Set the penalty/bonus to 0 to switch either off. These come from ONE day of data (21 stock trades): the
#    weekly review checks them from now on, and they must be re-checked at the 11 Dec and 18 Dec checkpoints.
CONTINUATION_BONUS = 6.0
CONTINUATION_MIN_MOVE_PCT = 2.0

# ---------------------------------------------------------------------------
# Learning loop (added 26 Nov 2026) - learn every night, change the live rules only at the weekly meeting
# ---------------------------------------------------------------------------
# RULES_VERSION is stamped on every journal row, so the nightly rule lab knows which rules produced each score.
# Change it ONLY when the live scoring rules change (after a weekly-meeting decision).
# Time-of-day tilt (proposed 4 Dec 2026). SHADOW MODE until the weekly meeting turns TIME_TILT_LIVE on: the tilt is computed and logged
# (parts['time_tilt']) but does not change any score. When live (see RULES_VERSION: bump it then): entries 10:00-11:59 reached Target 1 far more
# often (53% silent / 80% alerted) than entries after 12:00 (12-29%). So the score gets +TIME_TILT_MORNING_BONUS in the morning window
# and -TIME_TILT_LATE_PENALTY from TIME_TILT_LATE_FROM. 9:15-9:59 is neutral. ONE week of data (about 32 silent winners): the weekly
# review and the lab (candidate lift_time_tilt) re-check it. Set both numbers to 0 to switch it off.
TIME_TILT_LIVE = False
TIME_TILT_MORNING_FROM, TIME_TILT_MORNING_UNTIL = "10:00", "12:00"
TIME_TILT_MORNING_BONUS = 5.0
TIME_TILT_LATE_FROM = "12:00"
TIME_TILT_LATE_PENALTY = 5.0

RULES_VERSION = "v2-2026-11-26"
# Cap on silent paper trades per day (the lower 60-64.9 band adds trades; this keeps quote traffic bounded).
SILENT_MAX_PER_DAY = 80
# After each session the bot writes a nightly learning report (journal/lab/) and sends a short note to Telegram.
NIGHTLY_LEARNING_TELEGRAM = True

# GitHub stops a hosted job 6 hours (360 min) after it starts - on 27 Nov 2026 the bot started at 09:00 and was cut off at 15:00:39, before the
# 15:10 square-off, so open trades were never closed and no end-of-day summary was sent. The bot now ends ITSELF JOB_LIMIT_MINUTES after it
# starts if that is earlier than SESSION_END, squares everything off 2 minutes before, and says so in the "Bot started" message.
# Start the bot at about 09:15 (cron-job.org timers at 09:15 and 09:25) so the whole session fits: 09:15 + 5h58m = 15:13.
JOB_LIMIT_MINUTES = 358

# ---------------------------------------------------------------------------
# Capital protection (added 27 Nov 2026, Ajith: the advisor's risk is Rs 2,000-4,000 per lot, ours went past Rs 5,000)
# ---------------------------------------------------------------------------
# WORST-CASE loss on ONE lot at the stoploss, INCLUDING the assumed slippage on both sides:
#     cost per lot x (STOPLOSS_PCT + 2 x PAPER_SLIPPAGE_PCT) / 100   must be <= MAX_LOSS_PER_LOT
# With the 18% stop and 1% slippage each side that is about 20% of the cost, so a Rs 4,000 cap means one lot may cost at most about Rs 20,000
# (the Rs 35,000 limit above would allow Rs 7,000 of loss). Signals over the cap get the same treatment as over-budget ones: a cheaper strike
# chosen by reasons if one passes the checks, otherwise skipped (counted in the summary). None = no loss cap.
MAX_LOSS_PER_LOT = 4000

# ---------------------------------------------------------------------------
# No alert against the day's move (added 27 Nov 2026, Ajith's one rule change for the week)
# ---------------------------------------------------------------------------
# A trade that goes against what the stock/index is doing TODAY is not alerted: a call when it is down, a put when it is up, by more than this
# many percent versus yesterday's close (APLAPOLLO put at 12:13 on 27 Nov, premium -30% on the day because the stock was rallying; the daily
# trend alone said "bearish"). The signal is still tracked silently for the journal and the rule lab; no heads-up is sent either.
# None = off. Applies to stocks and indexes. The lab keeps comparing blocked against allowed trades, so it can be undone at a weekly meeting.
BLOCK_AGAINST_DAY_MOVE_PCT = 0.5

# ---------------------------------------------------------------------------
# No STOCK alert against NIFTY's direction (added 4 Dec 2026, Ajith's one rule change for the week of 7 Dec)
# ---------------------------------------------------------------------------
# A stock call needs NIFTY flat or up today, a stock put needs NIFTY flat or down (vs yesterday's close). STRICT line: any move against the trade
# blocks it (no flat zone: in the 26 Nov - 4 Dec journal a flat zone of 0.1-0.2% made the result much worse). Indexes are not gated (they ARE
# the market). Blocked signals are still paper-traded silently, and no heads-up is sent. Evidence (in-sample, 7 days): alerts agreeing with NIFTY
# 24, 13 wins, +Rs 34,679 (Plan A); against NIFTY 26, 7 wins, -Rs 62,574; held in both the early and the late half of the week. Review after 2 weeks
# (the lab candidate 'lift_nifty_gate' keeps measuring what the gate blocks). False = off.
BLOCK_AGAINST_NIFTY = True
# 16 Dec 2026 (15 Dec meeting follow-up, user decision): DEAD ZONE on the NIFTY gate. A stock CALL alerts only if NIFTY is at least +this % above
# yesterday's close, a PUT only if NIFTY is at least this % below it; with NIFTY inside the band no stock alert goes out (the signal is still
# paper-traded silently and logged as blocked_by "nifty_dead_zone"). Evidence (replay 30 Nov - 15 Dec, in-sample): stock alerts with NIFTY within 0.1% of
# flat reached T1 6 of 28 times (Plan A -59,564); live 86 alerts -28,749 vs 45 alerts +41,627 with a 0.2% band. 0 = the old strict gate.
NIFTY_DEAD_ZONE_PCT = 0.2

# Release stamp (added 4 Dec 2026): written on every journal row so the weekly review can compare trades BEFORE and AFTER each set of changes.
# Rows without a stamp are from before the stamps existed (26 Nov - 4 Dec). Change the tag whenever a weekly meeting changes a rule.
# ---- Daily profit / loss "heads-up" (MESSAGE ONLY: the bot keeps alerting and tracking so it keeps learning) ----
# One Telegram note per day, the first time Plan A (on DAY_LIMIT_A_CAPITAL) or Plan B (on DAY_LIMIT_B_CAPITAL) reaches its
# daily profit lock or loss limit. For real money you would stop and close; on paper nothing changes.
DAY_LIMITS_ENABLED = True
DAY_LIMIT_A_CAPITAL, DAY_LIMIT_A_LOCK, DAY_LIMIT_A_LOSS = 100000, 5000, 8000    # Rs1 lakh/month goal = about Rs4,760 a day
# Loss limit counts CLOSED trades only (an open trade that is merely down early does not trigger it); the profit lock counts closed + open
# marks. Tried from 10 Dec 2026 after the 9 Dec replay; reviewed at the 11 Dec meeting. Set False to count open marks as well.
DAY_LIMIT_LOSS_ON_CLOSED = True
DAY_LIMIT_B_CAPITAL, DAY_LIMIT_B_LOCK, DAY_LIMIT_B_LOSS = 50000, 5000, 5000
# 11 Dec 2026 meeting (decision 4): the fixed profit-lock note is replaced by a PROTECT note: once DAY_PROTECT_MIN_T1_HITS alerted trades have
# reached Target 1 today, the day is at least DAY_PROTECT_MIN_PNL up, and a trade is still open, you get one note per plan saying to bank it
# (replay 26 Nov-11 Dec, in-sample: Plan B +30,993 vs +28,995 for the fixed lock vs +24,745 for no limit). "lock" brings back the fixed +5,000 note.
DAY_LIMIT_PROFIT_MODE = "protect"
DAY_PROTECT_MIN_T1_HITS = 3
DAY_PROTECT_MIN_PNL = 3000
# Score trail (11 Dec 2026 meeting, DATA ONLY): journal/scores-<date>.jsonl records each stock's score (and bias) from SCORE_TRAIL_MIN upwards whenever it
# changes by 1 point or more, so we can later test "score rising towards 70" ideas for catching the earlier call. Changes no alert.
SCORE_TRAIL_ENABLED = True
SCORE_TRAIL_MIN = 55.0
TRADING_DAYS_PER_MONTH = 21

# ---- Charges estimate (LOGGING ONLY: adds est_charges / net P&L to the journal and the review; changes no trade) ----
# Rough option-trade costs; check the rates against your broker's contract note and correct them here.
CHARGES_BROKERAGE_PER_ORDER = 20.0      # flat Rs per order (buy and each sell order)
CHARGES_STT_SELL_PCT = 0.10             # % of the premium on the sell side
CHARGES_EXCHANGE_PCT = 0.0350           # % of premium turnover (buy + sell), NSE options
CHARGES_SEBI_PCT = 0.0001               # % of turnover
CHARGES_STAMP_BUY_PCT = 0.003           # % of the buy value
CHARGES_GST_PCT = 18.0                  # % on brokerage + exchange + SEBI fees

# Silent index-regime trades (decided 4 Dec 2026): keep logging the regime readings (journal/regime-<date>.jsonl) but do not open the
# silent paper trades - that test has been losing (12 trades, 4 wins, about -21k over 4 days).
REGIME_OPEN_TRADES = False
# Silent INDEX trigger tracker (index_triggers.py, 10 Dec 2026): paper-trades NIFTY/BANKNIFTY/FINNIFTY on three intraday triggers (previous-day-level
# break, VWAP flip, 60-minute range break), once per index/trigger/direction per day, tagged variant 'index_trigger'. No alerts, no rule changes;
# kept out of the normal silent statistics and shown in its own table. The decision to alert on any trigger is made at a weekly meeting.
INDEX_TRIGGERS_SHADOW = True
INDEX_RANGE_BREAK_PCT = 0.05

# ---- Early caution (decided 9 Dec 2026; MESSAGE ONLY - the stop stays where it is and the bot never exits early) ----
# One Telegram caution per alerted trade the first time its premium is CAUTION_DROP_PCT% below entry BEFORE Target 1. Every trade (alerted
# and silent) also records when it first fell to each CAUTION_MARKS level (dip_marks) and the caution itself, so the weekly review can measure
# whether acting on it would have saved money. Evidence (26 Nov - 8 Dec, 190 trades): of trades that fell 8% before T1, 45% hit the stop and
# 9% reached T1; stopped trades rarely recover (3 of 23 reached T1 later the same day).
# Profit-giveback note (11 Dec 2026, message only): a trade that was at least GIVEBACK_MIN_PEAK_PCT% in profit BEFORE Target 1 and has fallen back to within
# GIVEBACK_NEAR_COST_PCT% of the entry gets ONE note with the underlying's live reading and the cost-to-cost exit. The plan and stop are unchanged.
# Replay of 210 trades with price paths: peak >= 8% then back to cost -> 22 trades, 6 later reached T1, 8 hit the full stop; exiting at cost improved Plan B by about Rs 12.6k.
GIVEBACK_ENABLED = True
GIVEBACK_MIN_PEAK_PCT = 8.0
GIVEBACK_NEAR_COST_PCT = 1.0
CAUTION_ENABLED = True
CAUTION_DROP_PCT = 8.0
CAUTION_MARKS = (5, 8, 12, 15)

# ---- The 28 Dec 2026 PACKAGE (decided at the 24 Dec meeting; one place for the rules: package_rules.py) ----
# Stock alerts only (indexes unchanged), plus the 13:30 cutoff above. False = back to the rules of 16 Dec (also set NO_ALERTS_AFTER = "14:45").
PACKAGE_LIVE = True
EARLY_ALERT_SCORE = 65.0              # a STOCK alert needs this score (instead of ALERT_SCORE) before EARLY_ALERT_UNTIL
EARLY_ALERT_UNTIL = "11:00"
STOCK_VOLUME_RATIO_MIN = 0.8          # a stock's volume vs its 20-day average must be inside this band to alert
STOCK_VOLUME_RATIO_MAX = 10.0
STOCK_MIN_PREMIUM = 5.0               # Rs: the contract's entry price must be at least this (penny premiums stop out on one tick)
STOCK_PUT_MIN_NIFTY_DOWN_PCT = 0.5    # a stock PUT needs NIFTY at least this % below yesterday's close (calls keep NIFTY_DEAD_ZONE_PCT)
PACKAGE_START_DATE = "2026-12-28"       # first session under the package: the running totals in the end-of-day summary start a new section from here (also rule_lab.PACKAGE_START)
# Silent NEXT-EXPIRY test (user, 28 Dec 2026; DATA ONLY - changes no alert): when a stock's nearest monthly expiry is this many calendar days away or
# fewer, every signal that would alert also gets a silent paper trade on the SAME strike's side at the next month's at-the-money contract (journal
# variant "next_expiry"), so the weekly meeting can compare the two on real prices. One per stock per day. Set 0 to turn it off.
NEXT_EXPIRY_SHADOW_DAYS = 0        # 29 Dec: the roll below is now LIVE, so the shadow test is off (set 3 to log next-month twins again)
# NEXT-EXPIRY ROLL, LIVE (user decision, 29 Dec 2026, from the next session): for STOCKS, when the nearest monthly expiry is this many calendar days
# away or fewer (0 = expiry day), the bot skips that series and scans, scores and alerts on the NEXT month's contracts instead. This avoids the
# penny premiums, stale prices and thin spikes of the last sessions (TATACONSUM and AMBUJACEM on 29 Dec). Indexes keep their own (weekly) expiry.
# 0 = off (always the nearest expiry). With a Tuesday monthly expiry this applies on the Monday and the Tuesday itself.
NEXT_EXPIRY_ROLL_DAYS = 2

RELEASE_TAG = "2026-12-28-package"
RELEASE_NOTES = (
    "1 Jan 2027 (messages only): the nightly learning note now lists every blocked signal with its gate and what it would have made or lost, and per-gate totals (today and since the package) with a verdict; the running totals keep a fixed 2026 line next to the new-year YTD row. No rule changes. "
    "31 Dec (data only): nifty_tape.py writes one NIFTY/market row per scan (ATM option quotes, IV, OI walls, PCR, market breadth, heavyweights) to journal/nifty-tape-<date>.jsonl for the NIFTY study; no alert, gate or trade changes. "
    "31 Dec: stock/index contracts must have traded at least 50 lots today (ALERT_MIN_CONTRACT_LOTS = 50; 31 Dec weekly meeting, RVNL 14 lots); the running totals add a YTD row from 2027 and the Package row keeps counting from 28 Dec. "
    "29 Dec: stock options within 2 days of the monthly expiry now use the NEXT month's contracts (NEXT_EXPIRY_ROLL_DAYS = 2; first applies 25-27 Jan 2027, as 30 Dec is already the January series); contracts that have not traded today are never alerted (stale-price guard); "
    "28 Dec: PACKAGE LIVE (24 Dec meeting, package_rules.py): stock alert at score 65 before 11:00, stock volume 0.8-10x, no alerts from 13:30, premium at least Rs 5, stock puts need NIFTY <= -0.5%; stop 20% / T1 +15% unchanged; silent index tests still run to 14:45; "
    "23 Dec (logging only): a second run on the same day no longer overwrites the first run's regime/scores/blocked/after-exit/daylimits files, and the running totals keep a restarted day's earlier trades; "
    "23 Dec: if a GitHub Actions run is cancelled (SIGINT/SIGTERM) the bot now closes open paper positions at the last price, saves the journal and sends a short 'session stopped early' summary instead of just dying (no trading rule change); "
    "22 Dec: data only - every journal row now carries volume_raw (today's volume, 20-day average, live or cached source) so an odd volume ratio can be checked; "
    "17 Dec: moved stops (cost-to-cost after T1) now fill at the stop level, gap logged (paper accounting only); "
    "16 Dec: NIFTY dead zone of 0.2% on the gate (a call needs NIFTY >= +0.2%, a put <= -0.2%; NIFTY_DEAD_ZONE_PCT; blocked_by nifty_dead_zone). Before that, 7 Dec: strict NIFTY-direction gate for stock alerts (BLOCK_AGAINST_NIFTY); blocked signals are tracked silently and logged in "
                 "journal/blocked-<date>.jsonl; sector reference logged only (sectors.py); after-exit premium log (journal/after-exit-<date>.jsonl); "
                 "time-of-day tilt in shadow mode (TIME_TILT_LIVE=False); one-per-day profit/loss limit message (day_limits.py); spot-path and "
                 "charges-estimate logging; silent index-regime trades off (readings still logged); early-caution message at -8% (message only) with dip-mark logging.")

# ---------------------------------------------------------------------------
# Silent intraday INDEX regime test (added 27 Nov 2026) - NO alerts, journal and rule lab only
# ---------------------------------------------------------------------------
# The bot's direction comes from the DAILY trend, so it cannot catch an intraday reversal (the advisor's NIFTY 25850 PE on 27 Nov, +20% by 11:21).
# Every REGIME_CHECK_SECONDS the bot reads NIFTY/BANKNIFTY/FINNIFTY: 15-minute EMA9 vs EMA20, price vs the day's VWAP, the day's change, and whether
# price broke the previous day's low/high. BEARISH = EMA9 below EMA20 AND below VWAP AND down REGIME_DAY_CHANGE_PCT or more; BULLISH = the mirror.
# Each reading is logged (journal/regime-<date>.jsonl). When an index turns BEARISH/BULLISH the bot opens a SILENT paper trade (ATM put/call, within the
# budget and loss cap), at most REGIME_MAX_TRADES_PER_INDEX per index per day and none after NO_ALERTS_AFTER. The rule lab compares them with the
# daily-trend index trades; nothing here sends an alert until a weekly meeting decides so.
INDEX_REGIME_SHADOW = True
REGIME_CHECK_SECONDS = 300
REGIME_DAY_CHANGE_PCT = 0.3
REGIME_MAX_TRADES_PER_INDEX = 3
