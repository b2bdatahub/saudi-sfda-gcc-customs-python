# Saudi SFDA API & GCC Bahrain Customs HS-Code Python SDK

[![mena-b2b-regulatory-mcp-servers MCP server](https://glama.ai/mcp/servers/b2bdatahub/mena-b2b-regulatory-mcp-servers/badges/score.svg)](https://glama.ai/mcp/servers/b2bdatahub/mena-b2b-regulatory-mcp-servers)
[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/b2bdatahub/mena-b2b-regulatory-mcp-servers)

Zero-bloat pure-HTTP **Python SDK & AI Agent examples** (OpenAI function calling, LangChain `@tool`, CLI) for **Saudi SFDA Drug Registration Lookup**, **Saudi Medical Device MDMA Lookup**, **SFDA Licensed Establishments & CR**, **SFDA Cosmetics (eCosma)**, and **GCC Bahrain HS-Code Tariff & Import Data API**.

Powered by **[B2B Data Hub](https://b2bdatahub.pages.dev)** on **Apify** (free accounts extract up to **25 verified public records per run** — zero personal PII).

- **Apify Store (20 Ready-to-Run Example Tasks):** https://apify.com/b2bdatahub
- **Hosted & Local MCP Server (92% Glama Score):** https://github.com/b2bdatahub/mena-b2b-regulatory-mcp-servers
- **Glama Listing:** https://glama.ai/mcp/servers/b2bdatahub/mena-b2b-regulatory-mcp-servers
- **mcpservers.org Listing:** https://mcpservers.org/servers/b2bdatahub/mena-b2b-regulatory-mcp-servers
- **Official Studio Hub:** https://b2bdatahub.pages.dev

---

## Supported Public Registries (5/5 Live APIs)

| Python Helper Method | Registry / Search Intent | Apify Actor Link | Records |
| --- | --- | --- | --- |
| `search_sfda_drugs(trade_name)` | **Saudi SFDA Drug Registration Python API** (SAR price, agent, status) | [b2bdatahub/saudi-sfda-drugs-registry-scraper](https://apify.com/b2bdatahub/saudi-sfda-drugs-registry-scraper) | 9,200+ |
| `search_sfda_medtech(product_name)` | **Saudi Medical Device MDMA Lookup** (risk class, AR license, expiry) | [b2bdatahub/saudi-sfda-medical-devices-scraper](https://apify.com/b2bdatahub/saudi-sfda-medical-devices-scraper) | 158,800+ |
| `search_sfda_facilities(company_name)` | **Saudi SFDA Licensed Establishments & CR/700** | [b2bdatahub/saudi-sfda-licensed-establishments-scraper](https://apify.com/b2bdatahub/saudi-sfda-licensed-establishments-scraper) | 28,100+ |
| `search_sfda_cosmetics(product_name)` | **Saudi SFDA Cosmetics & Perfumes (eCosma)** (GTIN, brand, importer) | [b2bdatahub/saudi-sfda-cosmetics-registry-scraper](https://apify.com/b2bdatahub/saudi-sfda-cosmetics-registry-scraper) | 3.2M+ |
| `search_bahrain_customs(hs_code_prefix, commodity_keyword)` | **GCC Bahrain HS Code Tariff API** (EN/AR, USD CIF, weights) | [b2bdatahub/bahrain-gcc-customs-trade-scraper](https://apify.com/b2bdatahub/bahrain-gcc-customs-trade-scraper) | 870,000+ |

---

## Quick Start (30 Seconds)

```bash
pip install -r requirements.txt
export APIFY_TOKEN="apify_api_..."   # Free token: https://console.apify.com/settings/integrations
```

```python
from sfda_gcc_client import SfdaGccClient

client = SfdaGccClient()

# 1. Saudi SFDA Human Drugs
drugs = client.search_sfda_drugs(trade_name="PANADOL", max_items=5)

# 2. Saudi Medical Devices (MDMA)
devices = client.search_sfda_medtech(product_name="Ultrasound", max_items=5)

# 3. Saudi Licensed Establishments (CR / 700)
facilities = client.search_sfda_facilities(company_name="الدواء", max_items=5)

# 4. Saudi SFDA Cosmetics (eCosma)
cosmetics = client.search_sfda_cosmetics(product_name="Shampoo", max_items=5)

# 5. Bahrain & GCC Customs HS-Code Imports
imports = client.search_bahrain_customs(hs_code_prefix="30", year="2026", max_items=5)
```

---

## AI Agent & CLI Examples

- **One-command CLI lookup:** `python examples/quick_cli_demo.py drugs --query PANADOL --limit 5`
- **OpenAI function calling:** [`examples/openai_agents_example.py`](./examples/openai_agents_example.py)
- **LangChain `@tool` wrappers:** [`examples/langchain_tool_example.py`](./examples/langchain_tool_example.py)
- **Claude Desktop / Cursor / Windsurf MCP (zero install):** Use `https://mcp.apify.com/?tools=actors,docs,b2bdatahub/saudi-sfda-drugs-registry-scraper,b2bdatahub/saudi-sfda-medical-devices-scraper,b2bdatahub/saudi-sfda-licensed-establishments-scraper,b2bdatahub/saudi-sfda-cosmetics-registry-scraper,b2bdatahub/bahrain-gcc-customs-trade-scraper`

## Run Unit Tests (No Token Needed)

```bash
pytest tests/test_client.py
```

## License
MIT — Built & maintained by **[B2B Data Hub](https://b2bdatahub.pages.dev)**.
