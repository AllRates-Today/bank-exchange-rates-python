#!/usr/bin/env python3
"""Rebuild catalog.json, the README country table and the counts from the site's bank list.

Run: python3 scripts/gen_catalog.py   (needs node and ../astro-blog-starter-template)
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT.parent / "astro-blog-starter-template/src/data/commercial-banks.js"
BASE = "https://allratestoday.com/bank-exchange-rate-api"
JS = f"""
import {{ COUNTRIES, commercialBanks }} from {json.dumps(SITE.as_uri())};
const by = (a, b) => a.name.localeCompare(b.name);
console.log(JSON.stringify([...COUNTRIES].sort(by).map((c) => ({{
  code: c.code, name: c.name, currency: c.ccy, timezone: c.tz, central_bank: c.centralBank ?? null,
  banks: commercialBanks.filter((b) => b.country === c.code).sort(by).map((b) => ({{
    code: b.code, name: b.name, short: b.short ?? null, website: b.website ?? null, rates_url: b.ratesUrl ?? null }})),
}})).filter((c) => c.banks.length)));
"""
out = subprocess.run(["node", "--input-type=module", "-e", JS], capture_output=True, text=True, check=True).stdout
countries = json.loads(out)
n = sum(len(c["banks"]) for c in countries)
(ROOT / "bank_exchange_rates/catalog.json").write_text(
    json.dumps({"banks": n, "countries": countries}, ensure_ascii=False) + "\n", encoding="utf-8"
)

rows = "\n".join(
    f"| [{c['name']}]({BASE}/{c['code']}/) | `{c['code']}` | {c['currency']} | {len(c['banks'])} |" for c in countries
)
readme = (ROOT / "README.md").read_text(encoding="utf-8")
readme = re.sub(
    r"<!-- countries:start -->.*?<!-- countries:end -->",
    lambda _: f"<!-- countries:start -->\n| Country | Code | Currency | Banks |\n|---|---|---|---|\n{rows}\n<!-- countries:end -->",
    readme,
    flags=re.S,
)
pat = r"[\d,]+ commercial banks in \d+ countries"
new = f"{n:,} commercial banks in {len(countries)} countries"
(ROOT / "README.md").write_text(re.sub(pat, new, readme), encoding="utf-8")
toml = ROOT / "pyproject.toml"
toml.write_text(re.sub(pat, new, toml.read_text(encoding="utf-8")), encoding="utf-8")
print(new)
