"""Run python app.py to start one supervised campus session."""

import os
from getpass import getpass
from hmac import compare_digest

from events import Registry

MENU = "1 List   2 Register   3 Cancel   4 Add (admin)   0 Exit"


def number(label: str) -> int:
    """Read a positive decimal number or raise ValueError with a useful label."""
    raw = input(f"{label}: ").strip()
    if not raw.isdecimal() or len(raw) > 9 or int(raw) < 1:
        raise ValueError(f"{label} must be a positive integer (up to 9 digits).")
    return int(raw)


def add_as_admin(registry: Registry) -> None:
    """Check the key, add an event and print its ID. Return None.

    A missing or wrong key raises PermissionError. Bad details raise ValueError.
    Only a successful request changes the registry.
    """
    secret = os.getenv("CAMPUS_ADMIN_KEY", "")
    if not secret.strip():
        raise PermissionError(
            "Admin setup required. Set CAMPUS_ADMIN_KEY before launch."
        )
    supplied = getpass("Admin key: ")
    if not compare_digest(supplied.encode(), secret.encode()):
        raise PermissionError("Admin access denied.")
    event_id = registry.add_event(input("Title: "), number("Capacity"))
    print(f"Added event #{event_id}.")


def show_events(registry: Registry) -> None:
    """Print open events or an empty message. Leave bookings unchanged."""
    events = registry.list_available()
    if not events:
        print("No events available.")
    for event_id, title, free in events:
        print(f"#{event_id} {title} | Seats left: {free}")


def booking(registry: Registry, choice: str) -> None:
    """Read ID and name for option 2 or 3. Print the result or propagate ValueError."""
    event_id = number("Event ID")
    name = input("Student name: ")
    if choice == "2":
        free = registry.register(event_id, name)
        print(f"Registered for #{event_id}. Seats left: {free}")
    else:
        free = registry.cancel(event_id, name)
        print(f"Cancelled for #{event_id}. Seats left: {free}")


def handle_choice(registry: Registry, choice: str) -> None:
    """Run one menu action. Let run() handle permission and input errors."""
    if choice == "1":
        show_events(registry)
    elif choice in ("2", "3"):
        booking(registry, choice)
    elif choice == "4":
        add_as_admin(registry)
    else:
        print("Choose 0 to 4.")


def run(registry: Registry) -> None:
    """Process menu commands until 0. Report rejected actions and keep running."""
    while True:
        print(MENU)
        choice = input("Choice: ").strip()
        if choice == "0":
            return
        try:
            handle_choice(registry, choice)
        except (ValueError, PermissionError) as error:
            print(f"Error: {error}")


def main() -> None:
    """Start with one demo event. Exit discards this session's data."""
    registry = Registry()
    registry.add_event("Tech Talk", 1)
    try:
        run(registry)
    except (EOFError, KeyboardInterrupt):
        print("Session closed.")


if __name__ == "__main__":
    main()
