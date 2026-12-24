"""In-memory campus event rules. The menu checks admin access before creation."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Event:
    """Read-only event summary. It never exposes students' names."""

    event_id: int
    title: str
    capacity: int
    seats_left: int


@dataclass
class _Record:
    """Mutable data owned by one registry."""

    title: str
    capacity: int
    students: set[str] = field(default_factory=set)

    def summary(self, event_id: int) -> Event:
        """Return the current free count in a new immutable Event."""
        return Event(event_id, self.title, self.capacity, self.capacity - len(self.students))


def _text(value: str, label: str) -> str:
    """Return clean printable text or raise ValueError without changing state."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} is required.")
    if not value.isprintable() or len(value) > 80:
        raise ValueError(f"{label} must be at most 80 printable characters.")
    return " ".join(value.split())


class Registry:
    """Hold one session of events. A name identifies a student within an event."""

    def __init__(self):
        """Start with no events. IDs are assigned in creation order."""
        self._events: dict[int, _Record] = {}

    def add_event(self, title: str, capacity: int) -> Event:
        """Store one event and return its summary. The caller checks admin access.

        An empty or unsafe title or a non-positive/non-integer capacity raises
        ValueError. Rejected events do not consume an ID.
        """
        title = _text(title, "Title")
        if type(capacity) is not int or capacity < 1:
            raise ValueError("Capacity must be a positive integer.")
        event_id = len(self._events) + 1
        self._events[event_id] = _Record(title, capacity)
        return self._events[event_id].summary(event_id)

    def _lookup(self, event_id: int) -> _Record:
        """Find a stored record by integer ID or raise ValueError."""
        if type(event_id) is not int or event_id not in self._events:
            raise ValueError("Unknown event ID.")
        return self._events[event_id]

    def list_available(self) -> list[Event]:
        """Return new summaries in ID order for events with free seats. No writes."""
        return [r.summary(i) for i, r in self._events.items()
                if len(r.students) < r.capacity]

    def register(self, event_id: int, name: str) -> Event:
        """Book one seat for name at event_id and return the updated summary.

        Raise ValueError for an unknown ID, invalid name, duplicate or full
        event. On failure all existing bookings stay unchanged.
        """
        event = self._lookup(event_id)
        key = _text(name, "Student name").casefold()
        if key in event.students:
            raise ValueError("Already registered.")
        if len(event.students) >= event.capacity:
            raise ValueError("Event is full.")
        event.students.add(key)
        return event.summary(event_id)

    def cancel(self, event_id: int, name: str) -> Event:
        """Remove one booking for name at event_id and return its new summary.

        Raise ValueError for an unknown ID, invalid name or missing booking.
        A failed cancellation leaves all seats unchanged.
        """
        event = self._lookup(event_id)
        key = _text(name, "Student name").casefold()
        if key not in event.students:
            raise ValueError("No registration found.")
        event.students.remove(key)
        return event.summary(event_id)
