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


def refresh() -> Command:
    return {"type": REFRESH}


def sync_now() -> Command:
    return {"type": SYNC_NOW}


def show_message(text: str, timeout: int | None = None) -> Command:
    command: Command = {"type": SHOW_MESSAGE, "text": text}
    if timeout is not None:
        command["timeout"] = timeout
    return command
