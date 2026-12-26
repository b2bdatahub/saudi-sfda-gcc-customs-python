"""Pure-HTTP Python client for Saudi SFDA & Bahrain/GCC Customs public registries.

Calls B2B Data Hub's 5 public Apify Actors synchronously via the official Apify REST API:
  1. b2bdatahub/saudi-sfda-drugs-registry-scraper        (9,200+ human drugs)
  2. b2bdatahub/saudi-sfda-medical-devices-scraper       (158,800+ MDMA devices)
  3. b2bdatahub/saudi-sfda-licensed-establishments-scraper (28,100+ licensed establishments)
  4. b2bdatahub/saudi-sfda-cosmetics-registry-scraper    (3.2M+ eCosma cosmetics)
  5. b2bdatahub/bahrain-gcc-customs-trade-scraper        (870,000+ HS-code import flows)

Strictly public corporate & regulatory B2B records — zero personal PII.
Free Apify accounts extract up to 25 verified records per run.
"""

from __future__ import annotations

import os
from typing import Any

import httpx

APIFY_SYNC_ENDPOINT = (
    "https://api.apify.com/v2/acts/b2bdatahub~{slug}/run-sync-get-dataset-items"
)

ACTOR_SLUGS = {
    "drugs": "saudi-sfda-drugs-registry-scraper",
    "medtech": "saudi-sfda-medical-devices-scraper",
    "facilities": "saudi-sfda-licensed-establishments-scraper",
    "cosmetics": "saudi-sfda-cosmetics-registry-scraper",
    "bahrain_customs": "bahrain-gcc-customs-trade-scraper",
}


def _clamp_items(max_items: int) -> int:
    return max(1, min(int(max_items), 1000))


class SfdaGccClient:
    """Zero-bloat pure-HTTP client for Saudi SFDA & Bahrain GCC Customs APIs."""

    def __init__(
        self,
        apify_token: str | None = None,
        timeout: float = 120.0,
        http_client: httpx.Client | None = None,
    ) -> None:
        self.token = (apify_token if apify_token is not None else os.getenv("APIFY_TOKEN", "")).strip()
        self.timeout = timeout
        self._client = http_client

    def _require_token(self) -> str:
        if not self.token:
            raise ValueError(
                "APIFY_TOKEN is required. Get a free or paid token from "
                "https://console.apify.com/settings/integrations (free accounts get "
                "25 verified records per run) and pass apify_token=... or export APIFY_TOKEN."
            )
        return self.token

    def _run_actor(self, slug: str, payload: dict[str, Any]) -> list[dict[str, Any]]:
        token = self._require_token()
        url = APIFY_SYNC_ENDPOINT.format(slug=slug)
        headers = {"Authorization": f"Bearer {token}"}
        params = {"format": "json", "clean": "true"}

        if self._client is not None:
            resp = self._client.post(url, params=params, headers=headers, json=payload)
        else:
            with httpx.Client(timeout=self.timeout) as client:
                resp = client.post(url, params=params, headers=headers, json=payload)

        resp.raise_for_status()
        data = resp.json()
        return data if isinstance(data, list) else [data]

    def search_sfda_drugs(
        self,
        trade_name: str = "",
        max_items: int = 10,
        include_details: bool = True,
    ) -> list[dict[str, Any]]:
        """Lookup Saudi SFDA registered human drugs (SAR price, local agent, manufacturer)."""
        payload: dict[str, Any] = {
            "maxItems": _clamp_items(max_items),
            "includeDetails": bool(include_details),
        }
        if trade_name.strip():
            payload["tradeName"] = trade_name.strip()
        return self._run_actor(ACTOR_SLUGS["drugs"], payload)

    def search_sfda_medtech(
        self,
        product_name: str = "",
        max_items: int = 10,
        include_details: bool = True,
    ) -> list[dict[str, Any]]:
        """Lookup Saudi SFDA Medical Device Marketing Authorizations (MDMA)."""
        payload: dict[str, Any] = {
            "maxItems": _clamp_items(max_items),
            "includeDetails": bool(include_details),
        }
        if product_name.strip():
            payload["productName"] = product_name.strip()
        return self._run_actor(ACTOR_SLUGS["medtech"], payload)

    def search_sfda_facilities(
        self,
        company_name: str = "",
        max_items: int = 10,
        include_details: bool = True,
    ) -> list[dict[str, Any]]:
        """Lookup Saudi SFDA licensed B2B establishments & CR/700 numbers."""
        payload: dict[str, Any] = {
            "maxItems": _clamp_items(max_items),
            "includeDetails": bool(include_details),
        }
        if company_name.strip():
            payload["companyNameAR"] = company_name.strip()
        return self._run_actor(ACTOR_SLUGS["facilities"], payload)

    def search_sfda_cosmetics(
        self,
        product_name: str = "",
        max_items: int = 10,
        include_details: bool = True,
    ) -> list[dict[str, Any]]:
        """Lookup Saudi SFDA eCosma notified cosmetics & fragrances (GTIN, importer)."""
        payload: dict[str, Any] = {
            "maxItems": _clamp_items(max_items),
            "includeDetails": bool(include_details),
        }
        if product_name.strip():
            payload["productName"] = product_name.strip()
        return self._run_actor(ACTOR_SLUGS["cosmetics"], payload)

    def search_bahrain_customs(
        self,
        hs_code_prefix: str = "",
        commodity_keyword: str = "",
        year: str = "2026",
        max_items: int = 10,
        sort_by_value_desc: bool = True,
    ) -> list[dict[str, Any]]:
        """Lookup Bahrain & GCC Customs HS-code import statistics (USD CIF, weights)."""
        payload: dict[str, Any] = {
            "year": str(year).strip() or "2026",
            "maxItems": _clamp_items(max_items),
            "sortByValueDesc": bool(sort_by_value_desc),
        }
        if hs_code_prefix.strip():
            payload["hsCodePrefix"] = hs_code_prefix.strip()
        if commodity_keyword.strip():
            payload["commodityKeyword"] = commodity_keyword.strip()
        return self._run_actor(ACTOR_SLUGS["bahrain_customs"], payload)


# Module-level convenience helpers (read APIFY_TOKEN from environment)
def search_sfda_drugs(trade_name: str = "", max_items: int = 10) -> list[dict[str, Any]]:
    return SfdaGccClient().search_sfda_drugs(trade_name=trade_name, max_items=max_items)


def search_sfda_medtech(product_name: str = "", max_items: int = 10) -> list[dict[str, Any]]:
    return SfdaGccClient().search_sfda_medtech(product_name=product_name, max_items=max_items)


def search_sfda_facilities(company_name: str = "", max_items: int = 10) -> list[dict[str, Any]]:
    return SfdaGccClient().search_sfda_facilities(company_name=company_name, max_items=max_items)


def search_sfda_cosmetics(product_name: str = "", max_items: int = 10) -> list[dict[str, Any]]:
    return SfdaGccClient().search_sfda_cosmetics(product_name=product_name, max_items=max_items)


def search_bahrain_customs(
    hs_code_prefix: str = "",
    commodity_keyword: str = "",
    year: str = "2026",
    max_items: int = 10,
) -> list[dict[str, Any]]:
    return SfdaGccClient().search_bahrain_customs(
        hs_code_prefix=hs_code_prefix,
        commodity_keyword=commodity_keyword,
        year=year,
        max_items=max_items,
    )
