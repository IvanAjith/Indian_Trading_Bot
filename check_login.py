"""One-click health check of the Angel One login and data (run from the 'Check Angel One login' workflow).

It never trades and never touches the journal. It: logs in with the saved secrets (the same code the bot uses),
reads the NIFTY price, reads 15-minute candles and the daily history for NIFTY and one stock, and sends the
result to Telegram. Exit code 1 on any failure so the Actions run shows red.
"""
import datetime as dt
import sys

import telegram_notifier


def say(text: str):
    print(text)
    telegram_notifier.send_telegram_message(text)


def main() -> int:
    ok_lines, bad_lines = [], []
    try:
        from angelone_provider import AngelOneDataProvider
        prov = AngelOneDataProvider()          # login + instrument list, exactly as the bot does at start
        ok_lines.append("login OK (TOTP, PIN, API key and client code accepted)")
    except Exception as exc:
        say("❌ <b>Angel One login check FAILED</b>\n"
            f"{str(exc)[:300]}\n\n"
            "Check the GitHub secrets ANGELONE_API_KEY / ANGELONE_CLIENT_CODE / ANGELONE_PIN / ANGELONE_TOTP_SECRET "
            "(the TOTP secret is the long text next to the QR code, not the 6-digit code), then run this check again.")
        return 1

    try:
        inst = prov._find_equity_or_index_token("NIFTY", True)
        ltp = prov._get_ltp("NSE", inst.get("symbol") or "Nifty 50", inst["token"])
        ok_lines.append(f"NIFTY price read OK ({ltp:,.2f})")
    except Exception as exc:
        bad_lines.append(f"NIFTY price read failed: {str(exc)[:150]}")

    try:
        ctx = prov.get_intraday_context("NIFTY", True)
        if ctx:
            ok_lines.append("15-minute candles OK")
        else:
            now = dt.datetime.now()
            note = "market closed - normal outside 09:15-15:30" if (now.hour < 9 or now.hour >= 16
                                                                      or now.weekday() > 4) else "no data returned"
            ok_lines.append(f"15-minute candles: none ({note})")
    except Exception as exc:
        bad_lines.append(f"15-minute candles failed: {str(exc)[:150]}")

    try:
        hist = prov._get_historical_daily("NSE", prov._find_equity_or_index_token("RELIANCE", False)["token"])
        ok_lines.append(f"daily history OK (RELIANCE, {len(hist)} days)")
    except Exception as exc:
        bad_lines.append(f"daily history failed: {str(exc)[:150]}")

    if bad_lines:
        say("⚠️ <b>Angel One login works, but some data checks failed</b>\n" + "\n".join("• " + l for l in ok_lines + bad_lines))
        return 1
    say("✅ <b>Angel One check passed</b>\n" + "\n".join("• " + l for l in ok_lines) +
        "\n\nThe bot can log in and read data. Nothing was traded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
