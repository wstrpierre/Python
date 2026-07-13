from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / 'data'
DB_PATH = DATA_DIR / 'quant.duckdb'

# Earliest date fetched on a full backfill.
START_DATE = '2000-01-01'

# Universe of main indices: yfinance ticker -> (name, region, currency)
INDICES = {
    '^GSPC': ('S&P 500', 'US', 'USD'),
    '^NDX': ('Nasdaq 100', 'US', 'USD'),
    '^DJI': ('Dow Jones Industrial Average', 'US', 'USD'),
    '^RUT': ('Russell 2000', 'US', 'USD'),
    '^STOXX50E': ('Euro Stoxx 50', 'EU', 'EUR'),
    '^GDAXI': ('DAX', 'DE', 'EUR'),
    '^FCHI': ('CAC 40', 'FR', 'EUR'),
    '^FTSE': ('FTSE 100', 'GB', 'GBP'),
    '^SSMI': ('SMI', 'CH', 'CHF'),
    '^N225': ('Nikkei 225', 'JP', 'JPY'),
    '^HSI': ('Hang Seng', 'HK', 'HKD'),
    '^AXJO': ('S&P/ASX 200', 'AU', 'AUD'),
    '^GSPTSE': ('S&P/TSX Composite', 'CA', 'CAD'),
    '^BVSP': ('Bovespa', 'BR', 'BRL'),
    '^VIX': ('CBOE Volatility Index', 'US', 'USD'),
}

# Universe of main rate series: FRED series id -> (name, region, currency)
# Note: Euribor daily fixings are no longer published on FRED.
RATES = {
    'DFF': ('Effective Federal Funds Rate', 'US', 'USD'),
    'SOFR': ('SOFR', 'US', 'USD'),
    'DGS3MO': ('US Treasury 3M Constant Maturity', 'US', 'USD'),
    'DGS2': ('US Treasury 2Y Constant Maturity', 'US', 'USD'),
    'DGS5': ('US Treasury 5Y Constant Maturity', 'US', 'USD'),
    'DGS10': ('US Treasury 10Y Constant Maturity', 'US', 'USD'),
    'DGS30': ('US Treasury 30Y Constant Maturity', 'US', 'USD'),
    'ECBESTRVOLWGTTRMDMNRT': ('Euro Short-Term Rate (€STR)', 'EU', 'EUR'),
    'ECBDFR': ('ECB Deposit Facility Rate', 'EU', 'EUR'),
    'IUDSOIA': ('SONIA', 'GB', 'GBP'),
}

# Universe of MerQube indices: MerQube ticker -> (name, region, currency, kind, base_ticker).
# kind is 'base' (multi-constituent Base Index) or 'vt' (vol-target index built on a base index);
# base_ticker is the MERQUBE_INDICES key of the base index a 'vt' entry is built on (None for 'base').
# Source is manually downloaded CSV exports (data/merqube/levels/) -- no API key configured yet.
MERQUBE_INDICES = {
    'MQFDDABB': ('MerQube Diversified Alternative Funds ER Index (USD) Base Index', 'US', 'USD',
                 'base', None),
    'MQFDDA35': ('MerQube Diversified Alternative Funds 3.50% ER Index (USD)', 'US', 'USD',
                 'vt', 'MQFDDABB'),
    # No parameter document available yet for MQFDDIBB; name is a placeholder pending confirmation.
    'MQFDDIBB': ('MerQube MQFDDIBB Base Index (name unconfirmed)', 'US', 'USD', 'base', None),
}
