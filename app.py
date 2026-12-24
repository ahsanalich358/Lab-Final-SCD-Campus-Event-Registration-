"""Terminal menu for a single supervised session. Run with python app.py."""

import os
from getpass import getpass
from hmac import compare_digest

from events import Event, Registry


def display(event: Event) -> str:
    """Return a public event description without changing the booking."""
    return f"#{event.event_id} {event.title} | Seats left: {event.seats_left}/{event.capacity}"


def number(label: str) -> int:
    """Read a positive decimal from the terminal or raise ValueError."""
    raw = input(f"{label}: ").strip()
    if not (raw.isascii() and raw.isdecimal() and len(raw) <= 9 and int(raw) > 0):
        raise ValueError(f"{label} must be a positive integer (up to 9 digits).")
    return int(raw)


def add_as_admin(registry: Registry) -> Event:
    """Check the session key and read event details. Return the created event.

    A missing or wrong key raises PermissionError. Invalid details raise
    ValueError. Only a successful request changes the registry.
    """
    secret = os.getenv("CAMPUS_ADMIN_KEY", "")
    if not secret.strip():
        raise PermissionError("Admin setup required. Set CAMPUS_ADMIN_KEY before launch.")
    supplied = getpass("Admin key: ")
    if not compare_digest(supplied.encode(), secret.encode()):
        raise PermissionError("Admin access denied.")
    return registry.add_event(input("Title: "), number("Capacity"))


def run(registry: Registry) -> None:
    """Read commands until 0. Print results, recover from input errors and return None.

    Successful actions update registry. EOFError and KeyboardInterrupt leave
    the loop and are handled by the script entry point.
    """
    while True:
        print("\n1 List   2 Register   3 Cancel   4 Add (admin)   0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0":
                return
            if choice == "1":
                events = registry.list_available()
                print("\n".join(map(display, events)) or "No events available.")
            elif choice in ("2", "3"):
                event_id = number("Event ID")
                name = input("Student name: ")
                if choice == "2":
                    print("Registered.", display(registry.register(event_id, name)))
                else:
                    print("Cancelled.", display(registry.cancel(event_id, name)))
            elif choice == "4":
                print("Added.", display(add_as_admin(registry)))
            else:
                print("Choose 0 to 4.")
        except (ValueError, PermissionError) as error:
            print(f"Error: {error}")


def main() -> None:
    """Start a fresh registry with one demo event. Discard changes on exit."""
    registry = Registry()
    registry.add_event("Tech Talk", 1)
    try:
        run(registry)
    except (EOFError, KeyboardInterrupt):
        print("\nSession closed.")


if __name__ == "__main__":
    main()
