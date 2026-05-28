from pykoreader.snapshot import Snapshot


def test_from_payload_maps_known_fields():
    snap = Snapshot.from_payload(
        {
            "reading": True,
            "battery_level": 80,
            "book_title": "Foundation",
            "progress_percent": 42,
            "pages_left": 120,
            "annotations_count": 7,
            "frontlight": 30,
            "frontlight_on": True,
            "warmth": 5,
        }
    )
    assert snap.reading is True
    assert snap.battery_level == 80
    assert snap.book_title == "Foundation"
    assert snap.progress_percent == 42
    assert snap.pages_left == 120
    assert snap.annotations_count == 7
    assert snap.frontlight == 30
    assert snap.frontlight_on is True
    assert snap.warmth == 5


def test_missing_fields_default_to_none():
    snap = Snapshot.from_payload({"reading": True})
    assert snap.battery_level is None
    assert snap.book_title is None
    assert snap.warmth is None


def test_maps_new_telemetry_fields():
    snap = Snapshot.from_payload(
        {
            "koreader_version": "v2024.04",
            "highlights_count": 9,
            "notes_count": 3,
        }
    )
    assert snap.koreader_version == "v2024.04"
    assert snap.highlights_count == 9
    assert snap.notes_count == 3


def test_unknown_keys_go_to_extra():
    snap = Snapshot.from_payload({"reading": True, "future_field": 123})
    assert snap.extra == {"future_field": 123}
    assert not hasattr(snap, "future_field")


def test_empty_payload_is_valid():
    snap = Snapshot.from_payload({})
    assert snap.reading is None
    assert snap.extra == {}
