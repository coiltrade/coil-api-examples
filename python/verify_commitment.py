"""Recompute one committed day's sha256 from /api/board/proof and compare it to the log.

Free: the proof endpoint ships one complete day (free_verification_sample). Other dates need the
paid /api/board/asof payload; the same recipe applies to it. Recipe as documented by the endpoint:
sha256 over the UTF-8 bytes of canonical JSON {"date", "names"}: keys sorted, no whitespace,
a number equal to its integer value written without a decimal point.
"""
import hashlib
import json
from coil_client import get


def norm(x):
    if isinstance(x, bool):
        return x
    if isinstance(x, float) and x == int(x):
        return int(x)
    if isinstance(x, dict):
        return {k: norm(v) for k, v in x.items()}
    if isinstance(x, list):
        return [norm(v) for v in x]
    return x


def digest(date, names):
    body = json.dumps(norm({"date": date, "names": names}), separators=(",", ":"), sort_keys=True)
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    _, proof = get("/api/board/proof")
    s = proof["free_verification_sample"]
    got = digest(s["date"], s["names"])
    logged = [c["sha256"] for c in proof["commitments"] if c["date"] == s["date"]][-1]  # last entry wins
    print(s["date"], "recomputed", got)
    print(s["date"], "logged    ", logged)
    print("match" if got == logged == s["expected_sha256"] else "mismatch")
