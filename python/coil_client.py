"""Minimal Coil API client. Standard library only.

Free routes need no key. A free key goes in X-Coil-Key; a Coil Live licence in X-License-Key.
Research, not advice. Coil is read-only and never places orders.
"""
import json
import os
import urllib.error
import urllib.request

BASE = "https://coil.trade"


def get(path, key=None, license_key=None, timeout=20):
    """GET a Coil route. Returns (http_status, parsed_json). A 402 is returned, not raised."""
    headers = {"Accept": "application/json", "User-Agent": "coil-api-examples/0.1"}
    if key:
        headers["X-Coil-Key"] = key
    if license_key:
        headers["X-License-Key"] = license_key
    req = urllib.request.Request(BASE + path, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read() or b"{}")
        except ValueError:
            return e.code, {}


if __name__ == "__main__":
    status, free = get("/api/board/free")  # no key
    print(status, "as of", free.get("asof"))
    for book in free["books"].values():
        print(book["label"], book["regime_mode"], [n["sym"] for n in book["top3"]])
    if os.environ.get("COIL_KEY"):  # optional: a free key opens /api/board/regime
        status, regime = get("/api/board/regime", key=os.environ["COIL_KEY"])
        print(status, regime.get("tier"))
