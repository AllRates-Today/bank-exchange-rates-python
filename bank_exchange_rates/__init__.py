"""Buy and sell exchange rates from commercial banks worldwide.

Board rates are the retail prices each bank shows on its own website, read
hourly and quoted as home currency per 1 unit of foreign currency. They are
bank prices, not official rates.

    from bank_exchange_rates import BankExchangeRates

    client = BankExchangeRates(api_key="art_live_...")
    dbs = client.rate("sg", "dbs", "USD")
    print(dbs["buy"], dbs["sell"], dbs["bank_updated_at"])

Docs: https://allratestoday.com/docs#bank-rates
Bank codes: https://allratestoday.com/bank-exchange-rate-api/bank-codes/
"""

from .catalog import BANK_COUNT, COUNTRY_COUNT, banks, countries, country, find_banks
from .client import BankExchangeRates, BankExchangeRatesError

__version__ = "1.0.1"

__all__ = [
    "BankExchangeRates",
    "BankExchangeRatesError",
    "BANK_COUNT",
    "COUNTRY_COUNT",
    "banks",
    "countries",
    "country",
    "find_banks",
]
