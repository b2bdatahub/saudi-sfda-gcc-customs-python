"""One-command CLI lookup across Saudi SFDA & Bahrain GCC Customs registries.

Usage:
    export APIFY_TOKEN="apify_api_..."
    python examples/quick_cli_demo.py drugs --query PANADOL --limit 5
    python examples/quick_cli_demo.py medtech --query Ultrasound --limit 5
    python examples/quick_cli_demo.py facilities --query "الدواء" --limit 5
    python examples/quick_cli_demo.py cosmetics --query Shampoo --limit 5
    python examples/quick_cli_demo.py customs --hs 30 --limit 5
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sfda_gcc_client import SfdaGccClient


def main() -> None:
    parser = argparse.ArgumentParser(description="Query Saudi SFDA & Bahrain Customs B2B APIs.")
    parser.add_argument(
        "registry",
        choices=["drugs", "medtech", "facilities", "cosmetics", "customs"],
        help="Target public registry",
    )
    parser.add_argument("--query", default="", help="Product, trade name, company, or commodity keyword")
    parser.add_argument("--hs", default="", help="HS code prefix (customs only, e.g. 30 or 87)")
    parser.add_argument("--year", default="2026", help="Trade year (customs only)")
    parser.add_argument("--limit", type=int, default=5, help="Max records (free tier caps at 25)")
    args = parser.parse_args()

    client = SfdaGccClient()
    if args.registry == "drugs":
        rows = client.search_sfda_drugs(trade_name=args.query, max_items=args.limit)
    elif args.registry == "medtech":
        rows = client.search_sfda_medtech(product_name=args.query, max_items=args.limit)
    elif args.registry == "facilities":
        rows = client.search_sfda_facilities(company_name=args.query, max_items=args.limit)
    elif args.registry == "cosmetics":
        rows = client.search_sfda_cosmetics(product_name=args.query, max_items=args.limit)
    else:
        rows = client.search_bahrain_customs(
            hs_code_prefix=args.hs,
            commodity_keyword=args.query,
            year=args.year,
            max_items=args.limit,
        )

    print(json.dumps(rows, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
