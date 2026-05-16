# MixPay Custody — Fireblocks

Python FastAPI wrapper for **Fireblocks REST API**.

## Upstream

| MixPay | Fireblocks | Docs |
|--------|------------|------|
| Vaults | `GET /v1/vault/accounts` | https://developers.fireblocks.com/ |
| Transfer | `POST /v1/transactions` | same |
| Status | `GET /v1/transactions/{txId}` | same |

**Auth:** API key + RSA request signing.

TDD: TDD-028 · Port **5420**
