"""Shared service limits and representation contracts.

Checkout batches contain 1..50 lines, inclusive. Prices, fees and discounts
are integer cents. Tax is charged on discounted merchandise, not delivery.
Only paid orders may be packed. Public order projections exclude supplier
costs and operational notes; they are restricted to fulfillment staff.
"""
MAX_BATCH_LINES = 50
PUBLIC_ORDER_FIELDS = ("order_id", "customer_id", "total_cents", "status")
