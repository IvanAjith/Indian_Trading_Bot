"""Rough brokerage + tax estimate for an option trade (information only; rates live in config.py)."""
import config


def estimate(buy_value: float, sell_value: float, sell_orders: int = 1) -> float:
    """Charges in Rs for buying `buy_value` of premium and selling `sell_value` in `sell_orders` orders."""
    brokerage = config.CHARGES_BROKERAGE_PER_ORDER * (1 + max(sell_orders, 1))
    turnover = buy_value + sell_value
    exchange = turnover * config.CHARGES_EXCHANGE_PCT / 100.0
    sebi = turnover * config.CHARGES_SEBI_PCT / 100.0
    stt = sell_value * config.CHARGES_STT_SELL_PCT / 100.0
    stamp = buy_value * config.CHARGES_STAMP_BUY_PCT / 100.0
    gst = (brokerage + exchange + sebi) * config.CHARGES_GST_PCT / 100.0
    return round(brokerage + exchange + sebi + stt + stamp + gst, 2)
