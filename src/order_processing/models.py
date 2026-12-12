"""Immutable records exchanged by quotation and fulfillment endpoints."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Line:
    sku: str
    quantity: int
    unit_cents: int

@dataclass(frozen=True)
class Order:
    order_id: str
    customer_id: str
    total_cents: int
    supplier_cost_cents: int
    internal_note: str = ""
    status: str = "pending"
