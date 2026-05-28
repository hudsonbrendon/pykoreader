"""KOReader command protocol: type constants, builders, and the command queue."""

from __future__ import annotations

from typing import Any

# Command type strings returned to the device in the webhook response.
SET_FRONTLIGHT = "set_frontlight"
SHOW_MESSAGE = "show_message"
SET_WIFI = "set_wifi"
SYNC_NOW = "sync_now"
SET_WARMTH = "set_warmth"
SET_FRONTLIGHT_POWER = "set_frontlight_power"
PAGE_TURN = "page_turn"
GOTO_PAGE = "goto_page"
REFRESH = "refresh"
GOTO_CHAPTER = "goto_chapter"
TOGGLE_BOOKMARK = "toggle_bookmark"
SET_DARK_MODE = "set_dark_mode"
SUSPEND = "suspend"
RESTART = "restart"

Command = dict[str, Any]


def set_frontlight(value: int) -> Command:
    return {"type": SET_FRONTLIGHT, "value": value}


def set_warmth(value: int) -> Command:
    return {"type": SET_WARMTH, "value": value}


def set_frontlight_power(on: bool) -> Command:
    return {"type": SET_FRONTLIGHT_POWER, "value": on}


def set_wifi(on: bool) -> Command:
    return {"type": SET_WIFI, "value": on}


def page_turn(direction: int) -> Command:
    """direction: +1 next page, -1 previous page."""
    return {"type": PAGE_TURN, "value": direction}


def goto_page(page: int) -> Command:
    return {"type": GOTO_PAGE, "value": page}


def goto_chapter(direction: int) -> Command:
    """direction: +1 next chapter, -1 previous chapter."""
    return {"type": GOTO_CHAPTER, "value": direction}


def toggle_bookmark() -> Command:
    return {"type": TOGGLE_BOOKMARK}


def set_dark_mode(on: bool) -> Command:
    return {"type": SET_DARK_MODE, "value": on}


def suspend() -> Command:
    return {"type": SUSPEND}


def restart() -> Command:
    return {"type": RESTART}


def refresh() -> Command:
    return {"type": REFRESH}


def sync_now() -> Command:
    return {"type": SYNC_NOW}


def show_message(text: str, timeout: int | None = None) -> Command:
    command: Command = {"type": SHOW_MESSAGE, "text": text}
    if timeout is not None:
        command["timeout"] = timeout
    return command


# Types whose latest value wins (idempotent): a new one replaces the pending one
# of the same type. PAGE_TURN / GOTO_CHAPTER / TOGGLE_BOOKMARK are excluded — each
# is a discrete event. SHOW_MESSAGE is also excluded: each message is a distinct
# notification, so the device should display all queued messages, not just the latest.
COALESCE_TYPES = frozenset(
    {
        SET_FRONTLIGHT,
        SET_WIFI,
        SYNC_NOW,
        SET_WARMTH,
        SET_FRONTLIGHT_POWER,
        REFRESH,
        GOTO_PAGE,
        SET_DARK_MODE,
        SUSPEND,
        RESTART,
    }
)

# Cap so the queue cannot grow without bound while the device is offline.
MAX_QUEUED_COMMANDS = 20


class CommandQueue:
    """Holds commands pending for the device's next check-in.

    Idempotent types (see ``COALESCE_TYPES``) replace the pending command of the
    same type (last-write-wins) instead of accumulating; the queue is capped at
    ``max_size``.
    """

    def __init__(self, *, max_size: int = MAX_QUEUED_COMMANDS) -> None:
        self._items: list[Command] = []
        self._max = max_size

    def add(self, command: Command) -> None:
        command_type = command.get("type")
        if command_type is None:
            raise ValueError("command must have a 'type' key")
        if command_type in COALESCE_TYPES:
            self._items = [
                c for c in self._items if c.get("type") != command_type
            ]
        self._items.append(command)
        if len(self._items) > self._max:
            self._items = self._items[-self._max :]

    def drain(self) -> list[Command]:
        """Return all pending commands and clear the queue."""
        items, self._items = self._items, []
        return items

    @property
    def pending(self) -> list[Command]:
        """A copy of the pending commands (mutating it does not affect the queue)."""
        return list(self._items)

    def __len__(self) -> int:
        return len(self._items)
