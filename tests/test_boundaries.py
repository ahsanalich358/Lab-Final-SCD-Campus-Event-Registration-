"""Extra cases added after fixing the supplied equality defect."""

import pytest

from events import Registry


def test_refill_exactly_one_seat():
    registry = Registry()
    registry.add_event("Tech Talk", 1)
    registry.register(1, "Alice")
    assert registry.cancel(1, "Alice") == 1
    with pytest.raises(ValueError, match="No registration found"):
        registry.cancel(1, "Alice")
    assert registry.register(1, "Bilal") == 0
    with pytest.raises(ValueError, match="Event is full"):
        registry.register(1, "Hina")
    assert registry.cancel(1, "Bilal") == 1


def test_name_matching_and_independent_events():
    registry = Registry()
    registry.add_event("Talk", 2)
    registry.add_event("Debate", 1)
    registry.register(1, " Ali  Khan ")
    with pytest.raises(ValueError, match="Already registered"):
        registry.register(1, "ali khan")
    assert registry.register(2, "ali khan") == 0
    assert registry.cancel(1, "ALI KHAN") == 2
    assert registry.list_available() == [(1, "Talk", 2)]


@pytest.mark.parametrize("capacity", [0, -1, True, 1.5, "1"])
def test_bad_capacity_does_not_consume_id(capacity):
    registry = Registry()
    with pytest.raises(ValueError, match="Capacity"):
        registry.add_event("Talk", capacity)
    assert registry.add_event("Talk", 1) == 1


@pytest.mark.parametrize("title", ["", "  ", "A" * 81, "bad\x1b[31m"])
def test_invalid_title(title):
    registry = Registry()
    with pytest.raises(ValueError, match="Title"):
        registry.add_event(title, 1)
    assert registry.list_available() == []


def test_name_length_limit_and_failed_cancel():
    registry = Registry()
    registry.add_event("Talk", 1)
    name = "A" * 80
    registry.register(1, name)
    with pytest.raises(ValueError, match="80 printable"):
        registry.cancel(1, name + "A")
    assert registry.cancel(1, name) == 1


def test_list_is_independent_and_rules_are_silent(capsys):
    registry = Registry()
    registry.add_event("Talk", 2)
    registry.register(1, "Ali")
    rows = registry.list_available()
    assert rows == [(1, "Talk", 1)]
    rows.clear()
    assert registry.list_available() == [(1, "Talk", 1)]
    assert registry.cancel(1, "Ali") == 2
    assert capsys.readouterr() == ("", "")


def test_four_rejections_preserve_the_original_booking():
    registry = Registry()
    registry.add_event("Talk", 1)
    registry.register(1, "Ali")
    for event_id, name in [(1, " "), (999, "Ali"), (1, "Ali"), (1, "Sara")]:
        with pytest.raises(ValueError):
            registry.register(event_id, name)
        assert registry.list_available() == []
        assert registry.cancel(1, "Ali") == 1
        registry.register(1, "Ali")
