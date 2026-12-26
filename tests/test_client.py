"""Unit tests for sfda_gcc_client.py (no network or APIFY_TOKEN required)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import httpx
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sfda_gcc_client import ACTOR_SLUGS, SfdaGccClient


def _make_mock_client(captured: list[dict]) -> httpx.Client:
    def handler(request: httpx.Request) -> httpx.Response:
        captured.append(
            {
                "url": str(request.url),
                "auth": request.headers.get("authorization"),
                "body": json.loads(request.content.decode("utf-8")),
            }
        )
        return httpx.Response(200, json=[{"ok": True, "registry": request.url.path}])

    return httpx.Client(transport=httpx.MockTransport(handler))


def test_missing_token_raises_helpful_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("APIFY_TOKEN", raising=False)
    client = SfdaGccClient(apify_token="")
    with pytest.raises(ValueError, match="APIFY_TOKEN is required"):
        client.search_sfda_drugs("PANADOL")


def test_all_five_endpoints_and_payloads() -> None:
    captured: list[dict] = []
    client = SfdaGccClient(apify_token="test-token", http_client=_make_mock_client(captured))

    assert len(client.search_sfda_drugs(trade_name="PANADOL", max_items=9999)) == 1
    assert len(client.search_sfda_medtech(product_name="Stent", max_items=0)) == 1
    assert len(client.search_sfda_facilities(company_name="Pfizer", max_items=5)) == 1
    assert len(client.search_sfda_cosmetics(product_name="Shampoo", max_items=7)) == 1
    assert len(client.search_bahrain_customs(hs_code_prefix="30", commodity_keyword="MEDICAMENTS", max_items=12)) == 1

    assert len(captured) == 5
    assert ACTOR_SLUGS["drugs"] in captured[0]["url"]
    assert captured[0]["body"] == {"maxItems": 1000, "includeDetails": True, "tradeName": "PANADOL"}
    assert ACTOR_SLUGS["medtech"] in captured[1]["url"]
    assert captured[1]["body"] == {"maxItems": 1, "includeDetails": True, "productName": "Stent"}
    assert ACTOR_SLUGS["facilities"] in captured[2]["url"]
    assert captured[2]["body"] == {"maxItems": 5, "includeDetails": True, "companyNameAR": "Pfizer"}
    assert ACTOR_SLUGS["cosmetics"] in captured[3]["url"]
    assert captured[3]["body"] == {"maxItems": 7, "includeDetails": True, "productName": "Shampoo"}
    assert ACTOR_SLUGS["bahrain_customs"] in captured[4]["url"]
    assert captured[4]["body"] == {
        "year": "2026",
        "maxItems": 12,
        "sortByValueDesc": True,
        "hsCodePrefix": "30",
        "commodityKeyword": "MEDICAMENTS",
    }
    assert all(c["auth"] == "Bearer test-token" for c in captured)
