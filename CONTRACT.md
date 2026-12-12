# Orders service contract

- `POST /orders`: customer_id, product_id, quantity, amount.
- Calls Inventory `POST /reservations` before Payments `POST /payments`.
- Returns order_id, status, inventory result and payment result.

Dependencies: qodo-test-inventory, qodo-test-payments.
