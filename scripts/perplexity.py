#!/usr/bin/env python3
"""Perplexity research helper for Bull.

Reads PERPLEXITY_API_KEY from the environment.

Usage:
    python scripts/perplexity.py "What are the catalysts for NVDA this week?"
    python scripts/perplexity.py --model sonar-pro "..."
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    parser.add_argument("--model", default="sonar-pro")
    parser.add_argument(
        "--system",
        default=(
            "You are a financial research assistant. Be concise, cite sources, "
            "and surface anything that could move a stock in the next 60 days."
        ),
    )
    args = parser.parse_args()

    key = os.environ.get("PERPLEXITY_API_KEY")
    if not key:
        sys.exit("error: PERPLEXITY_API_KEY not set in environment")

    body = {
        "model": args.model,
        "messages": [
            {"role": "system", "content": args.system},
            {"role": "user", "content": args.query},
        ],
    }
    req = urllib.request.Request(
        "https://api.perplexity.ai/chat/completions",
        data=json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        sys.exit(f"perplexity request failed: {e.code} {e.read().decode()}")

    answer = data["choices"][0]["message"]["content"]
    print(answer)


if __name__ == "__main__":
    main()
