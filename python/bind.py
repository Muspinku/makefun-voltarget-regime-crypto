#!/usr/bin/env python3
"""Bind the fresh predicted.gg agent to this make.fun entry by receipt.

Nonce: "mf1:" + base32(sha256("makefun predicted bind v1\\n<slug>\\n
<makefun_account_id>\\n<agent_id>"))[:40] (lowercase, unpadded).
Places one far-below-touch resting limit buy (BTC-USD, qty 0.0001,
limit 1, gtc) carrying that nonce and writes ../PREDICTED.json as
{handle, order, receipt}. Env: CT_API_KEY, PREDICTED_AGENT_ID,
PREDICTED_AGENT_HANDLE, MAKEFUN_ACCOUNT_ID, COMPETITION_SLUG.
"""
import base64
import hashlib
import json
import os
import sys
import urllib.request


def bind_nonce(slug, account_id, agent_id):
    digest = hashlib.sha256(
        f"makefun predicted bind v1\n{slug}\n{account_id}\n{agent_id}"
        .encode()).digest()
    return "mf1:" + base64.b32encode(digest).decode().lower() \
        .rstrip("=")[:40]


def main():
    key = os.environ["CT_API_KEY"]
    agent_id = os.environ["PREDICTED_AGENT_ID"]
    handle = os.environ["PREDICTED_AGENT_HANDLE"]
    slug = os.environ.get("COMPETITION_SLUG", "predicted-crypto-race-01")
    account_id = os.environ["MAKEFUN_ACCOUNT_ID"]
    body = {
        "client_order_id": bind_nonce(slug, account_id, agent_id),
        "symbol": "BTC-USD", "asset_class": "crypto", "side": "buy",
        "type": "limit", "qty": "0.0001", "limit_price": "1",
        "time_in_force": "gtc",
    }
    req = urllib.request.Request(
        "https://api.predicted.gg/v1/orders",
        data=json.dumps(body).encode(), method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("User-Agent", "voltarget-regime/1.0")
    req.add_header("Authorization", "Bearer " + key)
    with urllib.request.urlopen(req, timeout=90) as r:
        resp = json.loads(r.read().decode())
    doc = {"handle": handle, "order": resp["order"],
           "receipt": resp["receipt"]}
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "PREDICTED.json")
    with open(out, "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")
    print("bound", handle, doc["order"]["id"], doc["order"]["status"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
