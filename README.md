# Orders Service

Coordinates stock reservation and payment for a checkout.

## Run
```bash
pip install -r requirements.txt
uvicorn app:app --port 8002
```

## Dependencies
- Calls `qodo-test-inventory` at `POST /reservations`.
- Calls `qodo-test-payments` at `POST /payments`.
- Invoked by `qodo-test-api-gateway` at `POST /orders`.

See [CONTRACT.md](CONTRACT.md).
