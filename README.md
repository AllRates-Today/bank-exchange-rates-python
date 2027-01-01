# Bank Exchange Rates API for Python

[![PyPI version](https://img.shields.io/pypi/v/bank-exchange-rates.svg)](https://pypi.org/project/bank-exchange-rates/)
[![Python versions](https://img.shields.io/pypi/pyversions/bank-exchange-rates.svg)](https://pypi.org/project/bank-exchange-rates/)
[![license](https://img.shields.io/pypi/l/bank-exchange-rates.svg)](https://github.com/AllRates-Today/bank-exchange-rates-python/blob/main/LICENSE)

**Live buy and sell exchange rates from 1,223 commercial banks in 124 countries.** Get the rates each bank shows on its own website (telegraphic transfer, cash notes and card boards), with the spread and the central bank's official rate for the same currency.

One API key covers SBI, HDFC, HSBC, DBS, Emirates NBD, Barclays, Commonwealth Bank, Bank of America and many more. Use it to compare banks, track remittance rates, or check what a bank charged against the official rate.

> Board rates are retail prices, not official rates. For tax, customs and accounting, use [`allratestoday-central-bank`](https://pypi.org/project/allratestoday-central-bank/).

## 📦 Installation

```bash
pip install bank-exchange-rates
```

Python 3.9+, no dependencies.

## 🔑 Get your API key

Get a free API key at [allratestoday.com/register](https://allratestoday.com/register). It works for the latest boards and single past days. Pass it as `api_key`, or set `ALLRATES_API_KEY`.

## 🏁 Quick start

```python
from bank_exchange_rates import BankExchangeRates

client = BankExchangeRates(api_key="art_live_...")

# DBS Bank Singapore: buying and selling rate for USD, in SGD
dbs = client.rate("sg", "dbs", "USD")
print(dbs["buy"], dbs["sell"], dbs["spread_pct"], dbs["official"])
# 1.275666 1.301063 1.971 1.2863

# Which bank in India sells USD cheapest right now?
best = client.compare("in", "USD")
print(best[0]["name"], best[0]["sell"], best[0]["basis"])
```

## 📚 Methods

| Method | Returns |
|---|---|
| `country(cc)` | Latest boards from every covered bank in the country |
| `bank(cc, bank, date=None)` | One bank's full board, latest or for a past day |
| `rate(cc, bank, currency, date=None)` | One bank, one currency |
| `history(cc, bank, currency, from_date=None, to_date=None)` | Daily buy and sell rows ([Medium plan and up](https://allratestoday.com/pricing/)) |
| `compare(cc, currency, side="sell")` | Banks sorted best first: lowest `sell` or highest `buy` |

Dates accept `"YYYY-MM-DD"`, `date` or `datetime`.

### Rate fields

| Field | Meaning |
|---|---|
| `buy` | What the bank pays you for 1 unit of the currency, in the home currency |
| `sell` | What the bank charges you for 1 unit |
| `mid` | Midpoint of buy and sell |
| `spread_pct` | (sell − buy) / mid, in percent |
| `official` | The central bank's official rate for the same currency, when it has one |
| `vs_official_pct` | How far the board mid sits from the official rate |
| `basis` | Which board: telegraphic transfer, cash notes, card and so on |

A value is `None` when the bank does not show it. Each board also carries `bank_updated_at` (the bank's own stamp) and `captured_at`. Boards are read hourly.

### Find a bank (no request)

```python
from bank_exchange_rates import banks, country, find_banks

country("ae")["currency"]          # 'AED'
[b["code"] for b in banks("sg")]
find_banks("hsbc")                 # HSBC in every covered country
```

### With pandas

```python
import pandas as pd

board = client.bank("in", "sbi")
df = pd.DataFrame(board["rates"]).set_index("ccy")
```

## 🛡️ Error handling

```python
from bank_exchange_rates import BankExchangeRatesError

try:
    client.rate("in", "sbi", "XXX")
except BankExchangeRatesError as err:
    print(err.status, err)
```

| `status` | Meaning |
|---|---|
| `None` | Invalid argument, network error or timeout |
| `401` | Missing or invalid API key |
| `403` | Your plan does not include this call |
| `404` | Country, bank, currency or day not covered |
| `429` | Quota or rate limit reached |

## 🌍 Countries covered

1,223 commercial banks in 124 countries. Bank codes: [full list](https://allratestoday.com/bank-exchange-rate-api/bank-codes/).

<!-- countries:start -->
| Country | Code | Currency | Banks |
|---|---|---|---|
| [Albania](https://allratestoday.com/bank-exchange-rate-api/al/) | `al` | ALL | 6 |
| [Algeria](https://allratestoday.com/bank-exchange-rate-api/dz/) | `dz` | DZD | 2 |
| [Angola](https://allratestoday.com/bank-exchange-rate-api/ao/) | `ao` | AOA | 6 |
| [Argentina](https://allratestoday.com/bank-exchange-rate-api/ar/) | `ar` | ARS | 8 |
| [Armenia](https://allratestoday.com/bank-exchange-rate-api/am/) | `am` | AMD | 13 |
| [Australia](https://allratestoday.com/bank-exchange-rate-api/au/) | `au` | AUD | 5 |
| [Austria](https://allratestoday.com/bank-exchange-rate-api/at/) | `at` | EUR | 15 |
| [Azerbaijan](https://allratestoday.com/bank-exchange-rate-api/az/) | `az` | AZN | 16 |
| [Bahrain](https://allratestoday.com/bank-exchange-rate-api/bh/) | `bh` | BHD | 1 |
| [Bangladesh](https://allratestoday.com/bank-exchange-rate-api/bd/) | `bd` | BDT | 23 |
| [Barbados](https://allratestoday.com/bank-exchange-rate-api/bb/) | `bb` | BBD | 2 |
| [Belarus](https://allratestoday.com/bank-exchange-rate-api/by/) | `by` | BYN | 7 |
| [Bermuda](https://allratestoday.com/bank-exchange-rate-api/bm/) | `bm` | USD | 1 |
| [Bhutan](https://allratestoday.com/bank-exchange-rate-api/bt/) | `bt` | BTN | 3 |
| [Bolivia](https://allratestoday.com/bank-exchange-rate-api/bo/) | `bo` | BOB | 7 |
| [Bosnia and Herzegovina](https://allratestoday.com/bank-exchange-rate-api/ba/) | `ba` | BAM | 10 |
| [Botswana](https://allratestoday.com/bank-exchange-rate-api/bw/) | `bw` | BWP | 5 |
| [Brunei](https://allratestoday.com/bank-exchange-rate-api/bn/) | `bn` | BND | 2 |
| [Bulgaria](https://allratestoday.com/bank-exchange-rate-api/bg/) | `bg` | EUR | 10 |
| [Cambodia](https://allratestoday.com/bank-exchange-rate-api/kh/) | `kh` | KHR | 9 |
| [Canada](https://allratestoday.com/bank-exchange-rate-api/ca/) | `ca` | CAD | 49 |
| [Cayman Islands](https://allratestoday.com/bank-exchange-rate-api/ky/) | `ky` | KYD | 1 |
| [China](https://allratestoday.com/bank-exchange-rate-api/cn/) | `cn` | CNY | 59 |
| [Costa Rica](https://allratestoday.com/bank-exchange-rate-api/cr/) | `cr` | CRC | 4 |
| [Croatia](https://allratestoday.com/bank-exchange-rate-api/hr/) | `hr` | EUR | 16 |
| [Cyprus](https://allratestoday.com/bank-exchange-rate-api/cy/) | `cy` | EUR | 1 |
| [Czechia](https://allratestoday.com/bank-exchange-rate-api/cz/) | `cz` | CZK | 10 |
| [Denmark](https://allratestoday.com/bank-exchange-rate-api/dk/) | `dk` | DKK | 4 |
| [Djibouti](https://allratestoday.com/bank-exchange-rate-api/dj/) | `dj` | DJF | 1 |
| [Dominican Republic](https://allratestoday.com/bank-exchange-rate-api/do/) | `do` | DOP | 4 |
| [Egypt](https://allratestoday.com/bank-exchange-rate-api/eg/) | `eg` | EGP | 11 |
| [Estonia](https://allratestoday.com/bank-exchange-rate-api/ee/) | `ee` | EUR | 4 |
| [Ethiopia](https://allratestoday.com/bank-exchange-rate-api/et/) | `et` | ETB | 21 |
| [Fiji](https://allratestoday.com/bank-exchange-rate-api/fj/) | `fj` | FJD | 1 |
| [Finland](https://allratestoday.com/bank-exchange-rate-api/fi/) | `fi` | EUR | 3 |
| [Georgia](https://allratestoday.com/bank-exchange-rate-api/ge/) | `ge` | GEL | 9 |
| [Germany](https://allratestoday.com/bank-exchange-rate-api/de/) | `de` | EUR | 47 |
| [Ghana](https://allratestoday.com/bank-exchange-rate-api/gh/) | `gh` | GHS | 11 |
| [Greece](https://allratestoday.com/bank-exchange-rate-api/gr/) | `gr` | EUR | 6 |
| [Guatemala](https://allratestoday.com/bank-exchange-rate-api/gt/) | `gt` | GTQ | 4 |
| [Guyana](https://allratestoday.com/bank-exchange-rate-api/gy/) | `gy` | GYD | 2 |
| [Haiti](https://allratestoday.com/bank-exchange-rate-api/ht/) | `ht` | HTG | 3 |
| [Honduras](https://allratestoday.com/bank-exchange-rate-api/hn/) | `hn` | HNL | 5 |
| [Hong Kong](https://allratestoday.com/bank-exchange-rate-api/hk/) | `hk` | HKD | 16 |
| [Hungary](https://allratestoday.com/bank-exchange-rate-api/hu/) | `hu` | HUF | 8 |
| [Iceland](https://allratestoday.com/bank-exchange-rate-api/is/) | `is` | ISK | 5 |
| [India](https://allratestoday.com/bank-exchange-rate-api/in/) | `in` | INR | 52 |
| [Indonesia](https://allratestoday.com/bank-exchange-rate-api/id/) | `id` | IDR | 27 |
| [Ireland](https://allratestoday.com/bank-exchange-rate-api/ie/) | `ie` | EUR | 2 |
| [Israel](https://allratestoday.com/bank-exchange-rate-api/il/) | `il` | ILS | 7 |
| [Italy](https://allratestoday.com/bank-exchange-rate-api/it/) | `it` | EUR | 4 |
| [Jamaica](https://allratestoday.com/bank-exchange-rate-api/jm/) | `jm` | JMD | 5 |
| [Japan](https://allratestoday.com/bank-exchange-rate-api/jp/) | `jp` | JPY | 72 |
| [Kazakhstan](https://allratestoday.com/bank-exchange-rate-api/kz/) | `kz` | KZT | 10 |
| [Kenya](https://allratestoday.com/bank-exchange-rate-api/ke/) | `ke` | KES | 11 |
| [Kosovo](https://allratestoday.com/bank-exchange-rate-api/xk/) | `xk` | EUR | 5 |
| [Kuwait](https://allratestoday.com/bank-exchange-rate-api/kw/) | `kw` | KWD | 8 |
| [Kyrgyzstan](https://allratestoday.com/bank-exchange-rate-api/kg/) | `kg` | KGS | 14 |
| [Laos](https://allratestoday.com/bank-exchange-rate-api/la/) | `la` | LAK | 7 |
| [Latvia](https://allratestoday.com/bank-exchange-rate-api/lv/) | `lv` | EUR | 5 |
| [Liechtenstein](https://allratestoday.com/bank-exchange-rate-api/li/) | `li` | CHF | 2 |
| [Lithuania](https://allratestoday.com/bank-exchange-rate-api/lt/) | `lt` | EUR | 2 |
| [Luxembourg](https://allratestoday.com/bank-exchange-rate-api/lu/) | `lu` | EUR | 1 |
| [Macau](https://allratestoday.com/bank-exchange-rate-api/mo/) | `mo` | MOP | 3 |
| [Madagascar](https://allratestoday.com/bank-exchange-rate-api/mg/) | `mg` | MGA | 1 |
| [Malawi](https://allratestoday.com/bank-exchange-rate-api/mw/) | `mw` | MWK | 2 |
| [Malaysia](https://allratestoday.com/bank-exchange-rate-api/my/) | `my` | MYR | 16 |
| [Maldives](https://allratestoday.com/bank-exchange-rate-api/mv/) | `mv` | MVR | 3 |
| [Malta](https://allratestoday.com/bank-exchange-rate-api/mt/) | `mt` | EUR | 2 |
| [Mauritius](https://allratestoday.com/bank-exchange-rate-api/mu/) | `mu` | MUR | 5 |
| [Mexico](https://allratestoday.com/bank-exchange-rate-api/mx/) | `mx` | MXN | 5 |
| [Moldova](https://allratestoday.com/bank-exchange-rate-api/md/) | `md` | MDL | 8 |
| [Mongolia](https://allratestoday.com/bank-exchange-rate-api/mn/) | `mn` | MNT | 8 |
| [Montenegro](https://allratestoday.com/bank-exchange-rate-api/me/) | `me` | EUR | 8 |
| [Mozambique](https://allratestoday.com/bank-exchange-rate-api/mz/) | `mz` | MZN | 5 |
| [Namibia](https://allratestoday.com/bank-exchange-rate-api/na/) | `na` | NAD | 1 |
| [Nepal](https://allratestoday.com/bank-exchange-rate-api/np/) | `np` | NPR | 10 |
| [Netherlands](https://allratestoday.com/bank-exchange-rate-api/nl/) | `nl` | EUR | 2 |
| [New Zealand](https://allratestoday.com/bank-exchange-rate-api/nz/) | `nz` | NZD | 3 |
| [Nicaragua](https://allratestoday.com/bank-exchange-rate-api/ni/) | `ni` | NIO | 4 |
| [Nigeria](https://allratestoday.com/bank-exchange-rate-api/ng/) | `ng` | NGN | 1 |
| [North Macedonia](https://allratestoday.com/bank-exchange-rate-api/mk/) | `mk` | MKD | 7 |
| [Norway](https://allratestoday.com/bank-exchange-rate-api/no/) | `no` | NOK | 14 |
| [Oman](https://allratestoday.com/bank-exchange-rate-api/om/) | `om` | OMR | 4 |
| [Pakistan](https://allratestoday.com/bank-exchange-rate-api/pk/) | `pk` | PKR | 4 |
| [Palestine](https://allratestoday.com/bank-exchange-rate-api/ps/) | `ps` | ILS | 2 |
| [Papua New Guinea](https://allratestoday.com/bank-exchange-rate-api/pg/) | `pg` | PGK | 2 |
| [Paraguay](https://allratestoday.com/bank-exchange-rate-api/py/) | `py` | PYG | 6 |
| [Philippines](https://allratestoday.com/bank-exchange-rate-api/ph/) | `ph` | PHP | 10 |
| [Poland](https://allratestoday.com/bank-exchange-rate-api/pl/) | `pl` | PLN | 38 |
| [Portugal](https://allratestoday.com/bank-exchange-rate-api/pt/) | `pt` | EUR | 2 |
| [Qatar](https://allratestoday.com/bank-exchange-rate-api/qa/) | `qa` | QAR | 4 |
| [Romania](https://allratestoday.com/bank-exchange-rate-api/ro/) | `ro` | RON | 11 |
| [Russia](https://allratestoday.com/bank-exchange-rate-api/ru/) | `ru` | RUB | 3 |
| [Rwanda](https://allratestoday.com/bank-exchange-rate-api/rw/) | `rw` | RWF | 1 |
| [Serbia](https://allratestoday.com/bank-exchange-rate-api/rs/) | `rs` | RSD | 15 |
| [Seychelles](https://allratestoday.com/bank-exchange-rate-api/sc/) | `sc` | SCR | 1 |
| [Singapore](https://allratestoday.com/bank-exchange-rate-api/sg/) | `sg` | SGD | 10 |
| [Slovakia](https://allratestoday.com/bank-exchange-rate-api/sk/) | `sk` | EUR | 9 |
| [Slovenia](https://allratestoday.com/bank-exchange-rate-api/si/) | `si` | EUR | 6 |
| [South Africa](https://allratestoday.com/bank-exchange-rate-api/za/) | `za` | ZAR | 3 |
| [South Korea](https://allratestoday.com/bank-exchange-rate-api/kr/) | `kr` | KRW | 11 |
| [Spain](https://allratestoday.com/bank-exchange-rate-api/es/) | `es` | EUR | 39 |
| [Sri Lanka](https://allratestoday.com/bank-exchange-rate-api/lk/) | `lk` | LKR | 13 |
| [Suriname](https://allratestoday.com/bank-exchange-rate-api/sr/) | `sr` | SRD | 3 |
| [Sweden](https://allratestoday.com/bank-exchange-rate-api/se/) | `se` | SEK | 6 |
| [Switzerland](https://allratestoday.com/bank-exchange-rate-api/ch/) | `ch` | CHF | 21 |
| [Taiwan](https://allratestoday.com/bank-exchange-rate-api/tw/) | `tw` | TWD | 29 |
| [Tajikistan](https://allratestoday.com/bank-exchange-rate-api/tj/) | `tj` | TJS | 3 |
| [Tanzania](https://allratestoday.com/bank-exchange-rate-api/tz/) | `tz` | TZS | 14 |
| [Thailand](https://allratestoday.com/bank-exchange-rate-api/th/) | `th` | THB | 11 |
| [The Bahamas](https://allratestoday.com/bank-exchange-rate-api/bs/) | `bs` | BSD | 1 |
| [Trinidad and Tobago](https://allratestoday.com/bank-exchange-rate-api/tt/) | `tt` | TTD | 3 |
| [Tunisia](https://allratestoday.com/bank-exchange-rate-api/tn/) | `tn` | TND | 7 |
| [Turkey](https://allratestoday.com/bank-exchange-rate-api/tr/) | `tr` | TRY | 23 |
| [Uganda](https://allratestoday.com/bank-exchange-rate-api/ug/) | `ug` | UGX | 4 |
| [Ukraine](https://allratestoday.com/bank-exchange-rate-api/ua/) | `ua` | UAH | 30 |
| [United Arab Emirates](https://allratestoday.com/bank-exchange-rate-api/ae/) | `ae` | AED | 8 |
| [United Kingdom](https://allratestoday.com/bank-exchange-rate-api/gb/) | `gb` | GBP | 9 |
| [United States](https://allratestoday.com/bank-exchange-rate-api/us/) | `us` | USD | 3 |
| [Uruguay](https://allratestoday.com/bank-exchange-rate-api/uy/) | `uy` | UYU | 2 |
| [Uzbekistan](https://allratestoday.com/bank-exchange-rate-api/uz/) | `uz` | UZS | 21 |
| [Vietnam](https://allratestoday.com/bank-exchange-rate-api/vn/) | `vn` | VND | 30 |
| [Zambia](https://allratestoday.com/bank-exchange-rate-api/zm/) | `zm` | ZMW | 3 |
<!-- countries:end -->

## 🔗 Links

- [Bank Exchange Rate API](https://allratestoday.com/bank-exchange-rate-api/) · [Documentation](https://allratestoday.com/docs#bank-rates) · [Status](https://allratestoday.com/status)
- Node.js: [`bank-exchange-rates`](https://www.npmjs.com/package/bank-exchange-rates) on npm
- Mid-market rates: [`allratestoday`](https://pypi.org/project/allratestoday/) · Official rates: [`allratestoday-central-bank`](https://pypi.org/project/allratestoday-central-bank/)

## 📜 License

MIT for this code. Free plan use of the rates needs a visible link to [allratestoday.com](https://allratestoday.com); paid plans need no link. Public display needs a paid plan. AllRatesToday is not affiliated with the banks listed.

<sub>AllRatesToday is a trading name of ALLRATESTODAY LIMITED, registered in England and Wales, company number 17660007.</sub>
