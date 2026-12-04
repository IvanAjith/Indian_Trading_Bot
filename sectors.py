"""
sectors.py
----------
Sector of each F&O stock and the sector's move today - a SECOND market reference, LOGGED ONLY (added 4 Dec 2026).
Nothing in the live rules uses it: the weekly review compares trades that agreed with their sector against those that did not,
so a weekly meeting can decide whether it should become a rule.

The sector move is the average % change (vs yesterday's close) of the OTHER F&O stocks of the same sector that the bot scans, so it needs
no extra API calls. A sector with fewer than MIN_PEERS scanned peers gets no reading (None). The mapping below is approximate (by main
business); symbols not listed are 'OTHER'.
"""

MIN_PEERS = 3

_GROUPS = {
    "BANKS": "PNB SBIN UNIONBANK BANKBARODA BANKINDIA CANBK MAHABANK INDIANB YESBANK IDFCFIRSTB KOTAKBANK HDFCBANK ICICIBANK FEDERALBNK "
             "RBLBANK AXISBANK BANDHANBNK INDUSINDBK CUB AUBANK KARURVYSYA UJJIVANSFB",
    "FINANCE": "JIOFIN SHRIRAMFIN LTF ABCAPITAL LICHSGFIN BAJFINANCE MANAPPURAM MUTHOOTFIN SBICARD BAJAJFINSV CHOLAFIN PNBHOUSING IRFC RECLTD PFC",
    "INSURANCE_CAPITAL_MKTS": "LICI ICICILIFE SBILIFE HDFCLIFE ICICIGI MFSL HDFCAMC ANGELONE BSE CDSL MCX MOTILALOFS 360ONE ANANDRATHI CAMS KFINTECH NAM-INDIA",
    "IT": "WIPRO TECHM COFORGE INFY HCLTECH KPITTECH TCS MPHASIS PERSISTENT LTM OFSS TATAELXSI SAGILITY",
    "PHARMA_HEALTHCARE": "BIOCON DRREDDY AUROPHARMA LUPIN LAURUSLABS SUNPHARMA CIPLA DIVISLAB ALKEM GLENMARK MANKIND TORNTPHARM ZYDUSLIFE ACUTAAS MAXHEALTH FORTIS APOLLOHOSP",
    "AUTO": "ASHOKLEY TMPV MARUTI M&M EICHERMOT BAJAJ-AUTO HEROMOTOCO TVSMOTOR FORCEMOT HYUNDAI ATHERENERG MOTHERSON SONACOMS BHARATFORG UNOMINDA BOSCHLTD",
    "METALS_MINING": "TATASTEEL NMDC COALINDIA HINDALCO HINDZINC SAIL VEDL NATIONALUM JSWSTEEL JINDALSTEL APLAPOLLO",
    "OIL_GAS": "RELIANCE ONGC GAIL BPCL HINDPETRO IOC OIL PETRONET",
    "POWER_RENEWABLE": "ADANIPOWER NHPC TATAPOWER POWERGRID NTPC ADANIGREEN JSWENERGY ADANIENSOL PREMIERENE WAAREEENER SUZLON INOXWIND",
    "DEFENCE_RAIL": "BEL HAL BDL MAZDOCK COCHINSHIP DATAPATTNS RVNL BHEL",
    "ELECTRICALS": "ABB SIEMENS CGPOWER POWERINDIA GVT&D CUMMINSIND POLYCAB KEI APARINDS ENRIN TIINDIA SOLARINDS",
    "ELECTRONICS_DURABLES": "DIXON KAYNES SYRMA AMBER PGEL CROMPTON VOLTAS BLUESTARCO HAVELLS",
    "REALTY_INFRA": "DLF GODREJPROP LODHA OBEROIRLTY PRESTIGE PHOENIXLTD NBCC LT GMRAIRPORT ADANIPORTS ADANIENT CONCOR",
    "BUILDING_MATERIALS": "ULTRACEMCO GRASIM AMBUJACEM SHREECEM ASTRAL SUPREMEIND PIDILITIND ASIANPAINT",
    "FMCG": "ITC HINDUNILVR MARICO DABUR VBL NESTLEIND BRITANNIA COLPAL GODREJCP TATACONSUM PATANJALI RADICO UNITDSPR GODFRYPHLP",
    "CONSUMER_RETAIL": "TITAN TRENT KALYANKJIL PAGEIND DMART JUBLFOOD INDHOTEL INDIGO VMM",
    "INTERNET": "ETERNAL SWIGGY NYKAA POLICYBZR PAYTM NAUKRI DELHIVERY",
    "CHEMICALS": "UPL SRF PIIND NAVINFLUOR COROMANDEL",
    "TELECOM": "IDEA BHARTIARTL INDUSTOWER",
}

SECTOR_OF = {sym: sector for sector, names in _GROUPS.items() for sym in names.split()}


def sector_of(symbol: str) -> str:
    return SECTOR_OF.get(symbol.upper(), "OTHER")


def sector_context(symbol: str, snap_by_symbol: dict):
    """{'sector', 'sector_chg_pct', 'sector_peers', 'sector_up_share'} for a stock; chg/share are None when fewer than MIN_PEERS peers
    were scanned (or the sector is unknown). Never raises."""
    try:
        sec = sector_of(symbol)
        out = {"sector": sec, "sector_chg_pct": None, "sector_peers": 0, "sector_up_share": None}
        if sec == "OTHER":
            return out
        moves = []
        for sym, snap in snap_by_symbol.items():
            if sym == symbol or SECTOR_OF.get(sym.upper()) != sec:
                continue
            pc = getattr(snap, "prev_close", 0)
            if pc and getattr(snap, "spot", 0):
                moves.append((snap.spot / pc - 1) * 100)
        out["sector_peers"] = len(moves)
        if len(moves) >= MIN_PEERS:
            out["sector_chg_pct"] = round(sum(moves) / len(moves), 2)
            out["sector_up_share"] = round(sum(1 for m in moves if m > 0) / len(moves), 2)
        return out
    except Exception:
        return {"sector": "OTHER", "sector_chg_pct": None, "sector_peers": 0, "sector_up_share": None}
