# Orders service contract

- `POST /orders`: customer_id, product_id, quantity, amount.
- Calls Inventory `POST /reservations` before Payments `POST /payments`.
- Returns order_id, status, inventory result and payment result.
- `POST /orders/{order_id}/cancel`: accepts an optional reason and required idempotency_key; starts cancellation for an order whose payment may already have started.
- Intended cancellation outcome: release reserved inventory, reverse or void payment as appropriate, prevent duplicate cancellation effects, and notify the customer of the final outcome.

Dependencies: qodo-test-inventory, qodo-test-payments.
