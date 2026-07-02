"""
data_sources.py
---------------
Phase 2: gather FREE, live information about a country before asking the AI.

Every function here is defensive: if a source is slow or down, it returns
empty/partial data instead of crashing the app. All sources are free and
need no API key.

Sources used:
- World Bank  -> country facts (capital, region, income level) + economy numbers
- DuckDuckGo  -> latest news headlines
"""

from __future__ import annotations

from functools import lru_cache

import requests

# Keep network calls short so the app never hangs.
TIMEOUT = 10


# ---------------------------------------------------------------------------
# 1. Country facts + name->code resolution (World Bank country list)
# ---------------------------------------------------------------------------
@lru_cache(maxsize=1)
def _country_list() -> list[dict]:
    """Fetch the full World Bank country list once and cache it."""
    try:
        resp = requests.get(
            "https://api.worldbank.org/v2/country",
            params={"format": "json", "per_page": 400},
            timeout=TIMEOUT,
        )
        resp.raise_for_status()
        payload = resp.json()
        return payload[1] if isinstance(payload, list) and len(payload) > 1 else []
    except Exception:
        return []


def get_country_facts(country: str) -> dict:
    """Return basic facts about a country by (fuzzy) name. Empty dict if not found."""
    name = (country or "").strip().lower()
    if not name:
        return {}

    countries = _country_list()
    match = None
    # exact match first, then "contains" match
    for c in countries:
        if c.get("name", "").lower() == name:
            match = c
            break
    if match is None:
        for c in countries:
            if name in c.get("name", "").lower():
                match = c
                break
    if match is None:
        return {}

    # World Bank aggregates (like "World") have region id == "NA"; skip those.
    region = match.get("region", {}).get("value", "")
    return {
        "name": match.get("name", country),
        "iso2": match.get("iso2Code", ""),
        "region": region or "N/A",
        "capital": match.get("capitalCity", "") or "N/A",
        "income_level": match.get("incomeLevel", {}).get("value", "N/A"),
    }


# ---------------------------------------------------------------------------
# 2. Economy numbers (World Bank indicators)
# ---------------------------------------------------------------------------
_INDICATORS = {
    "GDP growth (%)": "NY.GDP.MKTP.KD.ZG",
    "Inflation (%)": "FP.CPI.TOTL.ZG",
    "Unemployment (%)": "SL.UEM.TOTL.ZS",
    "GDP per capita (USD)": "NY.GDP.PCAP.CD",
    "Population": "SP.POP.TOTL",
}


def _fetch_indicator(iso2: str, code: str) -> tuple[str, str] | None:
    """Fetch the most recent non-null value for one World Bank indicator."""
    try:
        url = f"https://api.worldbank.org/v2/country/{iso2}/indicator/{code}"
        params = {"format": "json", "mrv": 5}  # last 5 years, newest first
        resp = requests.get(url, params=params, timeout=TIMEOUT)
        resp.raise_for_status()
        payload = resp.json()
        if not isinstance(payload, list) or len(payload) < 2 or not payload[1]:
            return None
        # Rows come newest-first; return the first one that has a value.
        for row in payload[1]:
            value = row.get("value")
            if value is not None:
                return (f"{value:,.1f}", row.get("date", ""))
        return None
    except Exception:
        return None


def get_economy(iso2: str) -> dict:
    """Return a dict of economy indicators. Empty if none available."""
    if not iso2:
        return {}
    result = {}
    for label, code in _INDICATORS.items():
        found = _fetch_indicator(iso2, code)
        if found:
            value, year = found
            # Population reads better as a whole number.
            if label == "Population":
                try:
                    value = f"{int(float(value.replace(',', ''))):,}"
                except ValueError:
                    pass
            result[label] = f"{value} (as of {year})"
    return result


# ---------------------------------------------------------------------------
# 3. Latest news (DuckDuckGo)
# ---------------------------------------------------------------------------
def get_news(query: str, max_results: int = 5) -> list[dict]:
    """Return a list of recent news headlines. Empty list on any problem."""
    try:
        from ddgs import DDGS  # imported lazily so app still runs if missing

        with DDGS() as ddgs:
            items = list(ddgs.news(query, max_results=max_results))
        return [
            {
                "title": it.get("title", ""),
                "date": it.get("date", ""),
                "source": it.get("source", ""),
                "body": (it.get("body", "") or "")[:200],
            }
            for it in items
        ]
    except Exception:
        return []


# ---------------------------------------------------------------------------
# 4. Put it all together into text for the AI prompt
# ---------------------------------------------------------------------------
def gather_live_context(country: str, field: str) -> tuple[str, dict]:
    """
    Collect all live data for a country and format it as a text block
    for the AI prompt. Also returns the raw pieces so the UI can show them.

    Returns: (context_text, raw_dict)
    """
    country = (country or "").strip()
    if not country:
        return "", {}

    facts = get_country_facts(country)
    iso2 = facts.get("iso2", "")
    economy = get_economy(iso2)

    # Keep the query short — DuckDuckGo returns fewer results for long queries.
    news = get_news(f"{country} visa jobs economy")
    if not news:  # fallback to a broader query
        news = get_news(f"{country} news")

    # Build a readable block for the AI.
    lines = [f"LIVE DATA ABOUT {country.upper()} (use this for up-to-date advice):"]

    if facts:
        lines += [
            "",
            "Country facts (World Bank):",
            f"- Region: {facts.get('region')}",
            f"- Capital: {facts.get('capital')}",
            f"- Income level: {facts.get('income_level')}",
        ]

    if economy:
        lines += ["", "Economy (World Bank):"]
        lines += [f"- {label}: {value}" for label, value in economy.items()]

    if news:
        lines += ["", "Recent news headlines:"]
        for n in news:
            date = f" ({n['date'][:10]})" if n.get("date") else ""
            lines += [f"- {n['title']}{date} — {n['source']}"]

    if len(lines) == 1:  # nothing was gathered
        return "", {"facts": {}, "economy": {}, "news": []}

    context_text = "\n".join(lines)
    raw = {"facts": facts, "economy": economy, "news": news}
    return context_text, raw
