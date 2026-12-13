import os
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

INVENTORY_URL = os.getenv("INVENTORY_URL", "http://localhost:8003")
PAYMENTS_URL = os.getenv("PAYMENTS_URL", "http://localhost:8004")
app = FastAPI(title="Orders Service", version="1.0.0")

class OrderRequest(BaseModel):
    customer_id: str
    product_id: str
    quantity: int
    amount: float

class CancellationRequest(BaseModel):
    reason: str | None = None
    idempotency_key: str

@app.get("/health")
def health():
    return {"service": "orders", "status": "ok"}

@app.post("/orders")
async def create_order(payload: OrderRequest):
    async with httpx.AsyncClient(timeout=5.0) as client:
        stock = await client.post(f"{INVENTORY_URL}/reservations", json={"product_id": payload.product_id, "quantity": payload.quantity})
        if stock.is_error:
            raise HTTPException(status_code=409, detail="Inventory reservation failed")
        payment = await client.post(f"{PAYMENTS_URL}/payments", json={"customer_id": payload.customer_id, "order_id": "demo-order", "amount": payload.amount})
        if payment.is_error:
            raise HTTPException(status_code=502, detail="Payment failed")
    return {"order_id": "demo-order", "status": "confirmed", "inventory": stock.json(), "payment": payment.json()}

@app.post("/orders/{order_id}/cancel")
async def cancel_order(order_id: str, payload: CancellationRequest):
    # Feature proposal: cancellation orchestration is intentionally incomplete.
    return {
        "order_id": order_id,
        "status": "cancellation_requested",
        "idempotency_key": payload.idempotency_key,
    }
