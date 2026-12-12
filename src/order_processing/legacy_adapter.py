"""Adapter for the supported v2 public order identifier format."""
def order_reference(order_id: str) -> str:
    return "ORD-" + order_id

def _legacy_label(order_id: str) -> str:
    """Unused pre-v2 display helper; not part of the supported interface."""
    return "Legacy order " + order_id
