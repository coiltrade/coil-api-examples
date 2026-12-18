# coil-api-examples

Small, standard-library Python examples for the Coil HTTP API.

**Coil** gives your AI agent a read on the US stock market: a regime gate per book (trade, be selective or stand down), sector rotation and scored leaders, each stock's entry window and hold state, and a BTC/ETH trend read.
**Your agent has data. Coil tells it when to act.** It pairs with data vendors and brokers such as Alpaca; it does not replace them.
**Read-only.** Coil never places orders and never touches your accounts. Research, not advice.

Docs: [coil.trade/developers](https://coil.trade/developers) · OpenAPI: [coil.trade/openapi.json](https://coil.trade/openapi.json)

## Three ways in

1. **No key, or a free key.** 9 documented endpoints need nothing, among them today's board sample (`/api/board/free`), the change hash (`/api/board/state`), the symbol list and the public commitment log (`/api/board/proof`). A free key (an email address, no card), sent as `X-Coil-Key`, opens 7 priced reads at no charge, with a shared 25 calls a day.
2. **A Coil Live licence.** $49/mo or $419/yr, 7-day trial. Send it as `X-License-Key`. It opens every per-call read without a per-call charge, plus the engine feed and the rulebook.
3. **Pay per call with x402.** From $0.001 a read in USDC, no account and no key. A priced route called with none of the three answers HTTP 402 with its price.

## Quickstart

No key, one command:

```bash
curl https://coil.trade/api/board/free
```

A free key (replace `you@example.com`):

```bash
curl -X POST https://coil.trade/api/key \
  -H 'Content-Type: application/json' \
  -d '{"email":"you@example.com"}'
```

Then read the regime gate:

```bash
curl https://coil.trade/api/board/regime -H "X-Coil-Key: YOUR_FREE_KEY"
```

Run the examples (Python 3, no installs):

```bash
cd python
python3 coil_client.py          # free board, no key
COIL_KEY=YOUR_FREE_KEY python3 alpaca_gate.py
python3 verify_commitment.py    # free, no key
```

## What is here

- `python/coil_client.py`: one `get()` helper over `urllib`. Sends `X-Coil-Key` or `X-License-Key` when given.
- `python/alpaca_gate.py`: reads the regime for one book and runs **your** order function only when the gate is open. `place_order()` is a stub you replace. Coil's call gates your code; it never sends the order.
- `python/verify_commitment.py`: recomputes one day's sha256 from `/api/board/proof` and prints `match` or `mismatch`.

## About the gate

`/api/board/regime` returns `regime_mode` per book. For the stock books (`spx`, `qqq`, `macro`) the example treats `NAMES_ON` as open; `SELECTIVE` as open with caution, only for a stock whose sector is in the book's `regime.green_sectors`, at your own reduced size (closed on `qqq`, whose green list uses its own groups); and `SECTORS_ON`, `INDEX_ONLY`, `RISK_OFF`, `DEGRADED`, any other value or any non-200 answer as closed. Leave the crypto book out of a stock gate. Read `regime.verdict` before you size anything. Without a key the route costs $0.005 a call over x402; the example reads the key from `COIL_KEY`.

## Freshness

Stocks re-score about every 5 minutes in US market hours and through the evening and overnight session (Sunday 6 PM to Friday 5 PM PT, paused 5 to 6 PM PT daily, US market holidays excepted). The free board sample is rebuilt about hourly in market hours. Poll `/api/board/state` (free) and read a priced route only when its hash moves.

## Disclaimer

Coil is an impersonal research publication, not investment advice. It never places orders for you or touches your accounts. Markets can lose money. Coil is not affiliated with Alpaca or any broker named here.

The examples in this repository are MIT licensed. The Coil service, its data and its name are not covered by that licence; use of the service is governed by the [terms](https://coil.trade/terms).
