"""The six required behaviours plus rejection of a blank name."""

import pytest

from events import Registry


def test_create_and_list():
    registry = Registry()
    assert registry.list_available() == []
    assert registry.add_event("Tech Talk", 2) == 1
    assert registry.list_available() == [(1, "Tech Talk", 2)]


def test_register():
    registry = Registry()
    registry.add_event("Tech Talk", 2)
    assert registry.register(1, "Ali") == 1
    assert registry.list_available() == [(1, "Tech Talk", 1)]


def test_duplicate():
    registry = Registry()
    registry.add_event("Tech Talk", 2)
    registry.register(1, "Ali")
    with pytest.raises(ValueError, match="Already registered"):
        registry.register(1, "Ali")
    assert registry.list_available() == [(1, "Tech Talk", 1)]


def test_invalid_id():
    registry = Registry()
    registry.add_event("Tech Talk", 1)
    with pytest.raises(ValueError, match="Unknown event ID"):
        registry.register(999, "Ali")
    assert registry.list_available() == [(1, "Tech Talk", 1)]


def test_capacity_limit():
    registry = Registry()
    registry.add_event("Tech Talk", 1)
    assert registry.register(1, "Ali") == 0
    with pytest.raises(ValueError, match="Event is full"):
        registry.register(1, "Sara")
    assert registry.list_available() == []
    assert registry.cancel(1, "Ali") == 1


def test_cancel():
    registry = Registry()
    registry.add_event("Tech Talk", 1)
    registry.register(1, "Ali")
    assert registry.cancel(1, "Ali") == 1
    assert registry.list_available() == [(1, "Tech Talk", 1)]


def test_blank_name():
    registry = Registry()
    registry.add_event("Tech Talk", 1)
    with pytest.raises(ValueError, match="Student name is required"):
        registry.register(1, "   ")
    assert registry.list_available() == [(1, "Tech Talk", 1)]
