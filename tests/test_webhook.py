import pytest

from pykoreader.snapshot import Snapshot
from pykoreader.webhook import parse_payload


def test_parse_payload_returns_snapshot():
    snap = parse_payload({"battery_level": 80, "reading": True})
    assert isinstance(snap, Snapshot)
    assert snap.battery_level == 80


def test_parse_payload_rejects_non_mapping():
    with pytest.raises(ValueError):
        parse_payload([1, 2, 3])
    with pytest.raises(ValueError):
        parse_payload("nope")
    with pytest.raises(ValueError):
        parse_payload(None)
