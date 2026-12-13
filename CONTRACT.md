# Orders service contract

- `POST /orders`: customer_id, product_id, quantity, amount.
- Calls Inventory `POST /reservations` before Payments `POST /payments`.
- Returns order_id, status, inventory result and payment result.
- `POST /orders/{order_id}/cancel`: accepts an optional reason and required idempotency_key; starts cancellation for an order whose payment may have already started.
- Intended cancellation outcome: release reserved inventory, reverse or void payment as appropriate, prevent duplicate cancellation effects, and notify the customer of the final outcome.
- Customer notification requirement: send exactly one customer-visible final outcome after cancellation reaches a terminal state. The message must identify the order, state whether cancellation succeeded or needs attention, and communicate the inventory and payment outcomes. Do not send a success notification while either compensation is incomplete. Retries must not create duplicate customer notifications.

Dependencies: qodo-test-inventory, qodo-test-payments.
