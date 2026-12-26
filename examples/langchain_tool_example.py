"""LangChain @tool wrapper example for Saudi SFDA & Bahrain GCC Customs.

Requirements:
    pip install httpx langchain-core
    export APIFY_TOKEN="apify_api_..."
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from langchain_core.tools import tool

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sfda_gcc_client import SfdaGccClient

_client = SfdaGccClient()


@tool
def sfda_drug_lookup(trade_name: str, max_items: int = 5) -> str:
    """Search official Saudi SFDA registered human drugs (SAR price, agent, status)."""
    rows = _client.search_sfda_drugs(trade_name=trade_name, max_items=max_items)
    return json.dumps(rows, ensure_ascii=False, indent=2)


@tool
def sfda_mdma_device_lookup(product_name: str, max_items: int = 5) -> str:
    """Search official Saudi SFDA Medical Device Marketing Authorizations (MDMA)."""
    rows = _client.search_sfda_medtech(product_name=product_name, max_items=max_items)
    return json.dumps(rows, ensure_ascii=False, indent=2)


@tool
def bahrain_hs_code_lookup(hs_code_prefix: str = "30", commodity_keyword: str = "", max_items: int = 5) -> str:
    """Search Bahrain & GCC Customs HS-code import statistics (USD CIF values)."""
    rows = _client.search_bahrain_customs(
        hs_code_prefix=hs_code_prefix,
        commodity_keyword=commodity_keyword,
        max_items=max_items,
    )
    return json.dumps(rows, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    print(sfda_drug_lookup.invoke({"trade_name": "PANADOL", "max_items": 3}))
