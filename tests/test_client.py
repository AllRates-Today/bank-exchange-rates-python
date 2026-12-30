import io
import json
import urllib.error
from datetime import date, datetime
from unittest import mock

import pytest

import bank_exchange_rates as ber
from bank_exchange_rates import BankExchangeRates, BankExchangeRatesError


def row(ccy, buy, sell, **kw):
    return {"ccy": ccy, "buy": buy, "sell": sell, **kw}


COUNTRY = {
    "country": "in",
    "banks": [
        {"bank": "a", "name": "A", "basis": "TT", "bank_updated_at": None, "rates": [row("USD", 94, 96), row("EUR", 1, 2)]},
        {"bank": "b", "name": "B", "basis": "TT", "bank_updated_at": "x", "rates": [row("USD", 95, 95.5, basis="cash")]},
        {"bank": "c", "name": "C", "basis": None, "bank_updated_at": None, "rates": [row("USD", None, 97, sell_only=True)]},
    ],
}


@pytest.fixture
def api():
    calls = []

    def fake(req, timeout):
        calls.append(req)
        return io.BytesIO(json.dumps(COUNTRY).encode())

    with mock.patch("urllib.request.urlopen", fake):
        yield BankExchangeRates("k1"), calls


def test_urls_and_key(api):
    c, calls = api
    c.country("IN")
    c.bank("in", "SBI", date=date(2026, 1, 5))
    c.rate("in", "sbi", "usd", date=datetime(2026, 1, 5, 12))
    c.history("in", "sbi", "USD", "2026-01-01", "2026-01-31")
    b = "https://allratestoday.com/api/v1/bank-rates/in"
    assert [r.full_url for r in calls] == [
        b,
        b + "/sbi?date=2026-01-05",
        b + "/sbi?ccy=USD&date=2026-01-05",
        b + "/sbi/history?ccy=USD&from=2026-01-01&to=2026-01-31",
    ]
    assert all(r.get_header("Authorization") == "Bearer k1" and "k1" not in r.full_url for r in calls)


def test_compare(api):
    c, calls = api
    assert [r["bank"] for r in c.compare("in", "usd")] == ["b", "a", "c"]
    buy = c.compare("in", "USD", side="buy")
    assert [r["bank"] for r in buy] == ["b", "a"]  # sell-only board left out
    assert buy[0]["basis"] == "cash" and buy[1]["basis"] == "TT"
    with pytest.raises(BankExchangeRatesError):
        c.compare("in", "USD", side="mid")


@pytest.mark.parametrize(
    "call",
    [
        lambda c: c.country("ind"),
        lambda c: c.bank("in", "../x"),
        lambda c: c.rate("in", "sbi", "US"),
        lambda c: c.bank("in", "sbi", date="2026-02-30"),
        lambda c: c.bank("in", "sbi", date="01/02/2026"),
    ],
)
def test_bad_arguments_send_nothing(api, call):
    c, calls = api
    with pytest.raises(BankExchangeRatesError):
        call(c)
    assert calls == []


def test_key_from_environment_or_error(monkeypatch):
    monkeypatch.delenv("ALLRATES_API_KEY", raising=False)
    with pytest.raises(BankExchangeRatesError, match="API key is required"):
        BankExchangeRates()
    monkeypatch.setenv("ALLRATES_API_KEY", "env")
    assert BankExchangeRates()._api_key == "env"


@pytest.mark.parametrize("body,text", [(b'{"error":"Unknown bank"}', "Unknown bank"), (b"<html>", "Not Found")])
def test_http_error(body, text):
    err = urllib.error.HTTPError("u", 404, "Not Found", {}, io.BytesIO(body))
    with mock.patch("urllib.request.urlopen", side_effect=err), pytest.raises(BankExchangeRatesError, match=text) as e:
        BankExchangeRates("k").bank("in", "nope")
    assert e.value.status == 404


@pytest.mark.parametrize("exc", [urllib.error.URLError("down"), TimeoutError("slow")])
def test_network_error(exc):
    with mock.patch("urllib.request.urlopen", side_effect=exc), pytest.raises(BankExchangeRatesError) as e:
        BankExchangeRates("k").country("in")
    assert e.value.status is None


def test_catalog():
    assert ber.BANK_COUNT == len(ber.banks()) > 1200
    assert ber.COUNTRY_COUNT == len(ber.countries()) > 100
    assert ber.country("AE")["currency"] == "AED" and ber.country("xx") is None
    assert any(b["code"] == "dbs" for b in ber.banks("sg"))
    assert len({b["country"] for b in ber.find_banks("hsbc")}) > 1
    assert ber.find_banks(" ") == []
    pairs = [(b["country"], b["code"]) for b in ber.banks()]
    assert len(pairs) == len(set(pairs))


def test_catalog_copies_are_safe_to_change():
    ber.country("sg")["banks"].clear()
    assert ber.banks("sg")
