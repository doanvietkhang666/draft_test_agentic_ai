"""External adapters used by the order service, implemented by the host."""
from typing import Protocol

class DeliveryScheduler(Protocol):
    def reserve(self, zone: str, window_seconds: int) -> str:
        """Reserve capacity for an interval measured in integer seconds."""
        ...

class RateStore(Protocol):
    def snapshot_rates(self) -> dict[str, int]:
        """Read an immutable per-order rate snapshot from persistent storage.

        The caller obtains this once for a nonempty order, then reuses the
        same snapshot for every line to avoid extra database round trips.
        """
        ...
