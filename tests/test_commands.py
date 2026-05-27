from pykoreader import commands as c


def test_command_type_constants():
    assert c.SET_FRONTLIGHT == "set_frontlight"
    assert c.SHOW_MESSAGE == "show_message"
    assert c.SET_WIFI == "set_wifi"
    assert c.SYNC_NOW == "sync_now"
    assert c.SET_WARMTH == "set_warmth"
    assert c.SET_FRONTLIGHT_POWER == "set_frontlight_power"
    assert c.PAGE_TURN == "page_turn"
    assert c.GOTO_PAGE == "goto_page"
    assert c.REFRESH == "refresh"


def test_value_builders():
    assert c.set_frontlight(40) == {"type": "set_frontlight", "value": 40}
    assert c.set_warmth(10) == {"type": "set_warmth", "value": 10}
    assert c.set_frontlight_power(True) == {"type": "set_frontlight_power", "value": True}
    assert c.set_wifi(False) == {"type": "set_wifi", "value": False}
    assert c.page_turn(1) == {"type": "page_turn", "value": 1}
    assert c.page_turn(-1) == {"type": "page_turn", "value": -1}
    assert c.goto_page(50) == {"type": "goto_page", "value": 50}


def test_no_value_builders():
    assert c.refresh() == {"type": "refresh"}
    assert c.sync_now() == {"type": "sync_now"}


def test_show_message_builder():
    assert c.show_message("hi") == {"type": "show_message", "text": "hi"}
    assert c.show_message("hi", timeout=10) == {
        "type": "show_message", "text": "hi", "timeout": 10,
    }
