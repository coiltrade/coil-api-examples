"""Gate your own order code with Coil's regime read. Coil never places orders.

place_order() is yours: replace the stub with your own Alpaca (or other broker) call.
Coil's call only decides whether your code runs. Research, not advice.

Stock books only (spx, qqq, macro); the crypto book's modes mean other things.
NAMES_ON: open. SELECTIVE: open with caution, green-sector names only, at reduced size.
Anything else (SECTORS_ON, INDEX_ONLY, RISK_OFF, DEGRADED, missing): closed.
"""
import os
from coil_client import get


def place_order(symbol, mode):
    print("gate open for %s (%s): your own order code runs here" % (symbol, mode))  # replace this stub


def gate_open(book, sector):
    status, regime = get("/api/board/regime", key=os.environ.get("COIL_KEY"))
    if status != 200:
        return False, "no regime read (HTTP %s)" % status  # fail closed
    b = (regime.get("books") or {}).get(book) or {}
    mode = b.get("regime_mode")
    if mode == "NAMES_ON":
        return True, mode
    if mode == "SELECTIVE" and book != "qqq":  # qqq's green list uses its own groups, not pick sectors
        green = (b.get("regime") or {}).get("green_sectors") or []
        return (sector in green), "%s, sector %s" % (mode, sector or "none")
    return False, mode or "missing"


def run(symbol, book="spx", sector=None):
    ok, why = gate_open(book, sector)
    if ok:
        place_order(symbol, why)
    else:
        print("%s: gate closed (%s), nothing sent" % (symbol, why))


if __name__ == "__main__":
    run("HCA", book="spx", sector="Health Care")
