import os
import sys

import pytest

# Skip cleanly (rather than error) if the app's dependencies aren't installed.
for _mod in ("numpy", "PIL", "fastapi", "httpx", "anthropic"):
    pytest.importorskip(_mod)

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture(autouse=True)
def _offline(monkeypatch):
    """Keep tests off the network and away from real credentials."""
    from app.pricing import market

    monkeypatch.setenv("CARD_GRADER_DISABLE_AI", "1")
    monkeypatch.delenv("PRICECHARTING_TOKEN", raising=False)
    monkeypatch.setattr(market, "find_card", lambda *a, **k: [])
    yield
