import pykoreader


def test_version_exposed():
    assert pykoreader.__version__ == "0.1.0"


def test_public_api_reexports():
    from pykoreader import CommandQueue, Snapshot, commands, parse_payload

    assert pykoreader.Snapshot is Snapshot
    assert pykoreader.CommandQueue is CommandQueue
    assert pykoreader.parse_payload is parse_payload
    # builder reachable via the commands module
    assert commands.refresh() == {"type": "refresh"}
