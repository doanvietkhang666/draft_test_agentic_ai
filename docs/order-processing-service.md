# Order-processing service

The service quotes merchandise, allocates delivery capacity and packs paid
orders. Transports validate cart inputs before passing integer-cent amounts
to the quotation functions. Percentage rates use basis points (10,000 = 100%).
Supplier costs and operational notes are fulfillment-only fields and are not
exposed by customer endpoints. Public records contain order_id, customer_id,
total_cents and status. See contracts.py and ports.py for shared boundaries.

Supported entry points: api.quote, api.order_detail, inventory.reserve,
capacity.schedule_delivery, workflow.mark_packed, enrichment.enrich_lines.
The v2 identifier adapter is order_reference; underscore helpers are internal.
The rates adapter provides one snapshot for all lines in an order.

Run local checks: PYTHONPATH=src python -m unittest discover -s tests/unit -v
