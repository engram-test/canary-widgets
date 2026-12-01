import json
from pathlib import Path

import pytest
from widgets import Widget
from widgets.pricing import price_cents

CASES = json.loads((Path(__file__).parent / "cases" / "widgets.json").read_text())


@pytest.mark.parametrize("case", CASES, ids=[c["kind"] for c in CASES])
def test_price(case):
    widget = Widget(kind=case["kind"], quantity=case["quantity"])
    assert price_cents(widget) == case["expected_cents"]
