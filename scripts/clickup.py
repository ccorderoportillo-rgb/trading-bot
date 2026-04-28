#!/usr/bin/env python3
"""Post a ClickUp task as a notification from Bull.

Reads CLICKUP_API_TOKEN and CLICKUP_LIST_ID from the environment.

Usage:
    python scripts/clickup.py "[EOD] 2026-04-28" "Equity: $9,859. SPY: ..."
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("title")
    parser.add_argument("body")
    args = parser.parse_args()

    token = os.environ.get("CLICKUP_API_TOKEN")
    list_id = os.environ.get("CLICKUP_LIST_ID")
    if not token or not list_id:
        sys.exit("error: CLICKUP_API_TOKEN and CLICKUP_LIST_ID must be set")

    body = {
        "name": args.title,
        "markdown_description": args.body,
    }
    req = urllib.request.Request(
        f"https://api.clickup.com/api/v2/list/{list_id}/task",
        data=json.dumps(body).encode(),
        headers={
            "Authorization": token,
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        sys.exit(f"clickup request failed: {e.code} {e.read().decode()}")

    print(f"clickup task created: {data.get('url') or data.get('id')}")


if __name__ == "__main__":
    main()
