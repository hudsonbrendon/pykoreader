import pytest

from pykoreader.commands import (
    CommandQueue,
    MAX_QUEUED_COMMANDS,
    goto_page,
    page_turn,
    set_frontlight,
)


def test_drain_returns_and_clears():
    q = CommandQueue()
    q.add(set_frontlight(10))
    assert len(q) == 1
    drained = q.drain()
    assert drained == [{"type": "set_frontlight", "value": 10}]
    assert len(q) == 0
    assert q.drain() == []


def test_coalesce_last_write_wins_for_idempotent_types():
    q = CommandQueue()
    q.add(set_frontlight(10))
    q.add(set_frontlight(30))
    assert q.drain() == [{"type": "set_frontlight", "value": 30}]


def test_page_turn_is_not_coalesced():
    q = CommandQueue()
    q.add(page_turn(1))
    q.add(page_turn(1))
    assert q.drain() == [
        {"type": "page_turn", "value": 1},
        {"type": "page_turn", "value": 1},
    ]


def test_goto_page_is_coalesced():
    q = CommandQueue()
    q.add(goto_page(5))
    q.add(goto_page(9))
    assert q.drain() == [{"type": "goto_page", "value": 9}]


def test_queue_is_capped():
    q = CommandQueue()
    for i in range(MAX_QUEUED_COMMANDS + 5):
        q.add(page_turn(1))
    assert len(q) == MAX_QUEUED_COMMANDS


def test_pending_is_a_copy():
    q = CommandQueue()
    q.add(page_turn(1))
    q.pending.clear()
    assert len(q) == 1


def test_add_rejects_command_without_type():
    q = CommandQueue()
    with pytest.raises(ValueError):
        q.add({"value": 1})
