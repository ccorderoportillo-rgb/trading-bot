#!/usr/bin/env python3
"""Thin Alpaca REST wrapper for Bull.

Reads ALPACA_API_KEY, ALPACA_API_SECRET, ALPACA_BASE_URL from the environment.
Default base URL is the paper-trading endpoint.

Usage:
    python scripts/alpaca.py account
    python scripts/alpaca.py positions
    python scripts/alpaca.py orders [--status open]
    python scripts/alpaca.py quote SYMBOL
    python scripts/alpaca.py buy  SYMBOL QTY [--limit PRICE]
    python scripts/alpaca.py sell SYMBOL QTY [--limit PRICE]
    python scripts/alpaca.py trailing_stop SYMBOL QTY PERCENT
    python scripts/alpaca.py cancel ORDER_ID
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def _env(name, default=None, required=True):
    val = os.environ.get(name, default)
    if required and not val:
        sys.exit(f"error: {name} not set in environment")
    return val


def _request(method, path, body=None):
    base = _env("ALPACA_BASE_URL", "https://paper-api.alpaca.markets").rstrip("/")
    url = f"{base}{path}"
    headers = {
        "APCA-API-KEY-ID": _env("ALPACA_API_KEY"),
        "APCA-API-SECRET-KEY": _env("ALPACA_API_SECRET"),
        "Content-Type": "application/json",
    }
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = resp.read().decode()
            return json.loads(payload) if payload else {}
    except urllib.error.HTTPError as e:
        sys.exit(f"alpaca {method} {path} failed: {e.code} {e.read().decode()}")


def cmd_account(_):
    print(json.dumps(_request("GET", "/v2/account"), indent=2))


def cmd_positions(_):
    print(json.dumps(_request("GET", "/v2/positions"), indent=2))


def cmd_orders(args):
    qs = f"?status={args.status}" if args.status else ""
    print(json.dumps(_request("GET", f"/v2/orders{qs}"), indent=2))


def cmd_quote(args):
    # Latest trade endpoint (data API on a different host)
    data_base = "https://data.alpaca.markets"
    headers = {
        "APCA-API-KEY-ID": _env("ALPACA_API_KEY"),
        "APCA-API-SECRET-KEY": _env("ALPACA_API_SECRET"),
    }
    url = f"{data_base}/v2/stocks/{args.symbol}/trades/latest"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        print(resp.read().decode())


def _submit_order(body):
    print(json.dumps(_request("POST", "/v2/orders", body), indent=2))


def cmd_buy(args):
    body = {
        "symbol": args.symbol.upper(),
        "qty": str(args.qty),
        "side": "buy",
        "type": "limit" if args.limit else "market",
        "time_in_force": "day",
    }
    if args.limit:
        body["limit_price"] = str(args.limit)
    _submit_order(body)


def cmd_sell(args):
    body = {
        "symbol": args.symbol.upper(),
        "qty": str(args.qty),
        "side": "sell",
        "type": "limit" if args.limit else "market",
        "time_in_force": "day",
    }
    if args.limit:
        body["limit_price"] = str(args.limit)
    _submit_order(body)


def cmd_trailing_stop(args):
    body = {
        "symbol": args.symbol.upper(),
        "qty": str(args.qty),
        "side": "sell",
        "type": "trailing_stop",
        "trail_percent": str(args.percent),
        "time_in_force": "gtc",
    }
    _submit_order(body)


def cmd_cancel(args):
    _request("DELETE", f"/v2/orders/{args.order_id}")
    print(f"cancelled {args.order_id}")


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("account").set_defaults(func=cmd_account)
    sub.add_parser("positions").set_defaults(func=cmd_positions)

    p_orders = sub.add_parser("orders")
    p_orders.add_argument("--status", default="open", choices=["open", "closed", "all"])
    p_orders.set_defaults(func=cmd_orders)

    p_quote = sub.add_parser("quote")
    p_quote.add_argument("symbol")
    p_quote.set_defaults(func=cmd_quote)

    for name, fn in (("buy", cmd_buy), ("sell", cmd_sell)):
        p = sub.add_parser(name)
        p.add_argument("symbol")
        p.add_argument("qty", type=int)
        p.add_argument("--limit", type=float)
        p.set_defaults(func=fn)

    p_ts = sub.add_parser("trailing_stop")
    p_ts.add_argument("symbol")
    p_ts.add_argument("qty", type=int)
    p_ts.add_argument("percent", type=float)
    p_ts.set_defaults(func=cmd_trailing_stop)

    p_cancel = sub.add_parser("cancel")
    p_cancel.add_argument("order_id")
    p_cancel.set_defaults(func=cmd_cancel)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
