"""OpenAI function-calling example: Saudi SFDA Drugs + Bahrain HS-Code Tariffs.

Requirements:
    pip install httpx openai
    export APIFY_TOKEN="apify_api_..."
    export OPENAI_API_KEY="sk-..."
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sfda_gcc_client import SfdaGccClient

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "lookup_sfda_drugs",
            "description": "Search official Saudi SFDA registered human drugs (SAR price, local agent, manufacturer).",
            "parameters": {
                "type": "object",
                "properties": {
                    "trade_name": {"type": "string", "description": "Commercial drug name, e.g. PANADOL"},
                    "max_items": {"type": "integer", "default": 5},
                },
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "lookup_bahrain_customs",
            "description": "Search Bahrain & GCC Customs HS-code import flows (USD CIF values, weights, origin).",
            "parameters": {
                "type": "object",
                "properties": {
                    "hs_code_prefix": {"type": "string", "description": "HS code prefix, e.g. 30 for pharma"},
                    "commodity_keyword": {"type": "string", "description": "Keyword, e.g. MEDICAMENTS"},
                    "max_items": {"type": "integer", "default": 5},
                },
            },
        },
    },
]


def dispatch_tool(client: SfdaGccClient, name: str, args: dict) -> str:
    if name == "lookup_sfda_drugs":
        data = client.search_sfda_drugs(
            trade_name=args.get("trade_name", ""),
            max_items=args.get("max_items", 5),
        )
    elif name == "lookup_bahrain_customs":
        data = client.search_bahrain_customs(
            hs_code_prefix=args.get("hs_code_prefix", ""),
            commodity_keyword=args.get("commodity_keyword", ""),
            max_items=args.get("max_items", 5),
        )
    else:
        return json.dumps({"error": f"Unknown tool: {name}"})
    return json.dumps(data[:5], ensure_ascii=False, indent=2)


def main() -> None:
    from openai import OpenAI

    sfda = SfdaGccClient()
    llm = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

    messages: list[dict] = [
        {
            "role": "user",
            "content": (
                "Check PANADOL pricing and local agent in the Saudi SFDA drug registry, "
                "then pull top HS 30 (pharma) import flows into Bahrain for 2026."
            ),
        }
    ]
    first = llm.chat.completions.create(model="gpt-4o-mini", messages=messages, tools=TOOLS)
    msg = first.choices[0].message
    messages.append(msg.model_dump())

    for tc in msg.tool_calls or []:
        result = dispatch_tool(sfda, tc.function.name, json.loads(tc.function.arguments))
        messages.append({"role": "tool", "tool_call_id": tc.id, "content": result})

    final = llm.chat.completions.create(model="gpt-4o-mini", messages=messages)
    print(final.choices[0].message.content)


if __name__ == "__main__":
    main()
