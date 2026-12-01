"""Order pricing from config/pricing.toml, read once at import."""

import tomllib
from pathlib import Path

from widgets import Widget

PRICING = tomllib.loads(
    (Path(__file__).parents[1] / "config" / "pricing.toml").read_text()
)


def price_cents(widget: Widget) -> int:
    entry = PRICING[widget.kind]
    total = entry["base_cents"] * widget.quantity
    if widget.quantity >= entry.get("bulk_min", float("inf")):
        total -= total * entry["bulk_percent"] // 100
    return total
