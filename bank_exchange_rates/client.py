"""Client for the AllRatesToday Bank Exchange Rate API."""

import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import date as _date
from datetime import datetime as _datetime
from typing import Any, Dict, List, Optional, Union

DEFAULT_BASE_URL = "https://allratestoday.com"
DateLike = Union[str, _date, _datetime]


class BankExchangeRatesError(Exception):
    """A request failed or an argument was invalid.

    ``status`` is the HTTP status when the server answered, else ``None``.
    ``body`` is the decoded error response, when there was one.
    """

    def __init__(self, message: str, status: Optional[int] = None, body: Any = None):
        super().__init__(message)
        self.status = status
        self.body = body


class BankExchangeRates:
    """Live and past buy and sell rates from commercial banks.

    Args:
        api_key: Your AllRatesToday API key. Defaults to the
            ``ALLRATES_API_KEY`` environment variable. The free key covers
            latest boards and single past days; history ranges need the
            Medium plan or higher.
        base_url: API base URL.
        timeout: Request timeout in seconds.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 15,
    ):
        key = api_key or os.environ.get("ALLRATES_API_KEY")
        if not key:
            raise BankExchangeRatesError(
                "An API key is required. Pass api_key=... or set ALLRATES_API_KEY. "
                "Get a free API key at https://allratestoday.com/register"
            )
        self._api_key = key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def country(self, country: str) -> Dict[str, Any]:
        """Latest boards from every covered bank in one country, under ``banks``."""
        return self._get(f"/api/v1/bank-rates/{_cc(country)}")

    def bank(self, country: str, bank: str, date: Optional[DateLike] = None) -> Dict[str, Any]:
        """One bank's full board under ``rates``: the latest, or the one stored for ``date``.

        For a past day without a board, the API answers with the nearest
        earlier day (up to 5 days back) and says which in ``snapshot_date``.
        """
        return self._get(f"/api/v1/bank-rates/{_cc(country)}/{_code(bank)}", {"date": _day(date)})

    def rate(self, country: str, bank: str, currency: str, date: Optional[DateLike] = None) -> Dict[str, Any]:
        """One bank, one currency: ``buy``, ``sell``, ``spread_pct`` and the ``official`` rate."""
        return self._get(
            f"/api/v1/bank-rates/{_cc(country)}/{_code(bank)}",
            {"ccy": _ccy(currency), "date": _day(date)},
        )

    def history(
        self,
        country: str,
        bank: str,
        currency: str,
        from_date: Optional[DateLike] = None,
        to_date: Optional[DateLike] = None,
    ) -> Dict[str, Any]:
        """Daily buy and sell rows for one bank and currency (Medium plan and up).

        Defaults to the last year. Billed as one call per month covered.
        """
        return self._get(
            f"/api/v1/bank-rates/{_cc(country)}/{_code(bank)}/history",
            {"ccy": _ccy(currency), "from": _day(from_date), "to": _day(to_date)},
        )

    def compare(self, country: str, currency: str, side: str = "sell") -> List[Dict[str, Any]]:
        """Every covered bank in a country for one currency, best rate first.

        ``side="sell"`` sorts by the lowest price to buy the currency from the
        bank; ``side="buy"`` by the highest price the bank pays you. Costs one call.
        Boards differ (cash, transfer, card): check ``basis`` before comparing.
        """
        if side not in ("buy", "sell"):
            raise BankExchangeRatesError('side must be "buy" or "sell"')
        want = _ccy(currency)
        rows = [
            {
                **r,
                "bank": b["bank"],
                "name": b["name"],
                "bank_updated_at": b.get("bank_updated_at"),
                "basis": r.get("basis") or b.get("basis"),
            }
            for b in self.country(country)["banks"]
            for r in b["rates"]
            if r["ccy"] == want and r.get(side) is not None
        ]
        return sorted(rows, key=lambda r: r[side], reverse=side == "buy")

    def _get(self, path: str, params: Optional[Dict[str, Optional[str]]] = None) -> Dict[str, Any]:
        query = {k: v for k, v in (params or {}).items() if v}
        url = self.base_url + path + ("?" + urllib.parse.urlencode(query) if query else "")
        req = urllib.request.Request(
            url,
            headers={
                "Authorization": f"Bearer {self._api_key}",
                "Accept": "application/json",
                "User-Agent": "bank-exchange-rates-python",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            text = e.read().decode("utf-8", "replace")
            try:
                body = json.loads(text)
            except ValueError:
                body = text
            detail = (body.get("error") or body.get("message")) if isinstance(body, dict) else None
            raise BankExchangeRatesError(f"HTTP {e.code}: {detail or e.reason}", e.code, body) from None
        except urllib.error.URLError as e:
            raise BankExchangeRatesError(f"Request failed: {e.reason}") from None
        except (OSError, ValueError) as e:
            raise BankExchangeRatesError(f"Request failed: {e}") from None


def _cc(v: str) -> str:
    s = str(v).strip().lower()
    if not re.fullmatch(r"[a-z]{2}", s):
        raise BankExchangeRatesError(f'Invalid country code: {v}. Use two letters, e.g. "in" or "sg".')
    return s


def _code(v: str) -> str:
    s = str(v).strip().lower()
    if not re.fullmatch(r"[a-z0-9_-]{2,30}", s):
        raise BankExchangeRatesError(
            f"Invalid bank code: {v}. See banks() or https://allratestoday.com/bank-exchange-rate-api/bank-codes/"
        )
    return s


def _ccy(v: str) -> str:
    s = str(v).strip().upper()
    if not re.fullmatch(r"[A-Z]{3}", s):
        raise BankExchangeRatesError(f'Invalid currency code: {v}. Use ISO 4217, e.g. "USD".')
    return s


def _day(v: Optional[DateLike]) -> Optional[str]:
    if v is None:
        return None
    s = v.strftime("%Y-%m-%d") if isinstance(v, _date) else str(v)
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
            raise ValueError
        _datetime.strptime(s, "%Y-%m-%d")
    except ValueError:
        raise BankExchangeRatesError(f"Invalid date: {v}. Use YYYY-MM-DD.") from None
    return s
