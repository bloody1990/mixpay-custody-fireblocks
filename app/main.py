from fastapi import FastAPI
from pydantic import BaseModel
import uuid

app = FastAPI(title="MixPay Fireblocks Custody", version="0.1.0")


class CustodyTransfer(BaseModel):
    transfer_id: str
    client_id: str
    vault_id: str
    asset: str
    amount: str
    destination_address: str


@app.get("/health")
def health():
    return {"service": "mixpay-custody-fireblocks"}


@app.get("/v1/vaults")
def list_vaults(client_id: str):
    return {"clientId": client_id, "vaults": [{"id": "vault-1", "name": "Treasury"}]}


@app.post("/v1/transfers", status_code=202)
def transfer(body: CustodyTransfer):
    return {
        "status": "submitted",
        "txHash": "fb-" + uuid.uuid4().hex[:16],
        "provider": "fireblocks",
        "transferId": body.transfer_id,
    }
