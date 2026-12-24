"""Menu behaviour with simulated terminal input and temporary admin credentials."""

import runpy
from secrets import token_hex

import pytest

import app
from events import Registry


def enter(monkeypatch, *answers):
    """Supply the given answers to input in order."""
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt: next(replies))


def test_four_specific_errors_and_recovery(monkeypatch, capsys):
    registry = Registry()
    registry.add_event("Tech Talk", 1)
    registry.register(1, "Ali")
    enter(
        monkeypatch,
        "2",
        "1",
        " ",
        "2",
        "999",
        "Ali",
        "2",
        "1",
        "Ali",
        "2",
        "1",
        "Sara",
        "0",
    )
    app.run(registry)
    output = capsys.readouterr().out
    for message in [
        "Student name is required.",
        "Unknown event ID.",
        "Already registered.",
        "Event is full.",
    ]:
        assert output.count(f"Error: {message}\n{app.MENU}") == 1
    assert "Traceback" not in output
    assert registry.cancel(1, "Ali") == 1


def test_script_round_trip(monkeypatch, capsys):
    enter(monkeypatch, "1", "2", "1", "Ali", "1", "3", "1", "Ali", "1", "0")
    runpy.run_module("app", run_name="__main__")
    output = capsys.readouterr().out
    assert output.count("#1 Tech Talk | Seats left: 1") == 2
    assert "Registered for #1. Seats left: 0" in output
    assert "No events available." in output
    assert "Cancelled for #1. Seats left: 1" in output


def test_bad_choice_and_id(monkeypatch, capsys):
    enter(monkeypatch, "9", "2", "abc", "0")
    app.run(Registry())
    output = capsys.readouterr().out
    assert "Choose 0 to 4." in output
    assert "Event ID must be a positive integer" in output


def test_admin_success(monkeypatch, capsys):
    key = token_hex(16)
    monkeypatch.setenv("CAMPUS_ADMIN_KEY", key)
    monkeypatch.setattr(app, "getpass", lambda prompt: key)
    enter(monkeypatch, "4", "Debate", "2", "0")
    registry = Registry()
    app.run(registry)
    output = capsys.readouterr().out
    assert registry.list_available() == [(1, "Debate", 2)]
    assert "Added event #1." in output
    assert key not in output


def test_admin_missing_and_wrong_key(monkeypatch):
    registry = Registry()
    monkeypatch.delenv("CAMPUS_ADMIN_KEY", raising=False)
    with pytest.raises(PermissionError, match="setup required"):
        app.add_as_admin(registry)
    monkeypatch.setenv("CAMPUS_ADMIN_KEY", token_hex(16))
    monkeypatch.setattr(app, "getpass", lambda prompt: "")
    with pytest.raises(PermissionError, match="denied"):
        app.add_as_admin(registry)
    assert registry.list_available() == []


def test_end_of_input(monkeypatch, capsys):
    def closed(prompt):
        raise EOFError

    monkeypatch.setattr("builtins.input", closed)
    app.main()
    assert "Session closed." in capsys.readouterr().out
