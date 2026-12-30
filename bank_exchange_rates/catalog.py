"""Offline list of covered countries and banks. No request, no API key."""

import copy
import json
from pathlib import Path
from typing import Any, Dict, List, Optional

_DATA = json.loads((Path(__file__).parent / "catalog.json").read_text(encoding="utf-8"))
_COUNTRIES: List[Dict[str, Any]] = _DATA["countries"]

#: Number of covered banks in the bundled catalog.
BANK_COUNT: int = _DATA["banks"]
#: Number of covered countries in the bundled catalog.
COUNTRY_COUNT: int = len(_COUNTRIES)


def countries() -> List[Dict[str, Any]]:
    """Every covered country, sorted by name, each with its ``banks``.

    Keys: ``code`` (ISO 3166, lowercase), ``name``, ``currency``, ``timezone``,
    ``central_bank`` and ``banks``.
    """
    return copy.deepcopy(_COUNTRIES)


def country(code: str) -> Optional[Dict[str, Any]]:
    """One country by its two-letter code, or ``None``."""
    cc = code.strip().lower()
    return next((copy.deepcopy(c) for c in _COUNTRIES if c["code"] == cc), None)


def banks(country_code: Optional[str] = None) -> List[Dict[str, Any]]:
    """Covered banks, in one country or everywhere.

    Keys: ``country``, ``code``, ``name``, ``short``, ``website``, ``rates_url``.
    """
    cc = country_code.strip().lower() if country_code else None
    return [
        {"country": c["code"], **b}
        for c in _COUNTRIES
        if cc is None or c["code"] == cc
        for b in c["banks"]
    ]


def find_banks(query: str) -> List[Dict[str, Any]]:
    """Search banks by name, short name or code, or by an exact country name or code."""
    q = query.strip().lower()
    if not q:
        return []
    return [
        {"country": c["code"], **b}
        for c in _COUNTRIES
        for b in c["banks"]
        if q in f"{b['name']} {b['short'] or ''} {b['code']}".lower() or q in (c["name"].lower(), c["code"])
    ]
