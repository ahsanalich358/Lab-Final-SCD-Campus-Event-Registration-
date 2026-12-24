"""Rules for a single campus event session. No console input or output."""

MAX_TEXT = 80


def clean_text(value: str, label: str) -> str:
    """Return trimmed text with single spaces. Raise ValueError for unsafe input."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} is required.")
    if len(value) > MAX_TEXT or not value.isprintable():
        raise ValueError(f"{label} must be at most {MAX_TEXT} printable characters.")
    return " ".join(value.split())


def student_key(name: str) -> str:
    """Return one consistent name for booking and cancellation, or raise ValueError."""
    return clean_text(name, "Student name").casefold()


class Event:
    """One event with its own set of registered names."""

    def __init__(self, title: str, capacity: int):
        """Create an empty event. Invalid titles or capacities raise ValueError."""
        self.title = clean_text(title, "Title")
        if type(capacity) is not int or capacity < 1:
            raise ValueError("Capacity must be a positive integer.")
        self.capacity = capacity
        self.students = set()

    def seats_left(self) -> int:
        """Return the free count without changing any booking."""
        return self.capacity - len(self.students)


class Registry:
    """Store events by ID for one session. The menu checks admin access."""

    def __init__(self):
        """Start with an empty dictionary."""
        self._events = {}

    def add_event(self, title: str, capacity: int) -> int:
        """Store a valid event and return its new ID. ValueError leaves no record."""
        event = Event(title, capacity)
        event_id = len(self._events) + 1
        self._events[event_id] = event
        return event_id

    def list_available(self) -> list[tuple[int, str, int]]:
        """Return (ID, title, free seats) for each open event, without changing it."""
        available = []
        for event_id, event in self._events.items():
            free = event.seats_left()
            if free > 0:
                available.append((event_id, event.title, free))
        return available

    def _lookup(self, event_id: int) -> Event:
        """Find an event, even if full. Raise ValueError for an invalid ID."""
        if type(event_id) is not int or event_id not in self._events:
            raise ValueError("Unknown event ID.")
        return self._events[event_id]

    def register(self, event_id: int, name: str) -> int:
        """Book name at event_id and return the remaining seat count.

        An invalid ID, bad name, duplicate or full event raises ValueError.
        A rejected attempt changes no bookings.
        """
        event = self._lookup(event_id)
        key = student_key(name)
        if key in event.students:
            raise ValueError("Already registered.")
        if len(event.students) >= event.capacity:
            raise ValueError("Event is full.")
        event.students.add(key)
        return event.seats_left()

    def cancel(self, event_id: int, name: str) -> int:
        """Remove name from event_id and return the new free count.

        An invalid ID, bad name or missing booking raises ValueError.
        A failed cancellation changes no bookings.
        """
        event = self._lookup(event_id)
        key = student_key(name)
        if key not in event.students:
            raise ValueError("No registration found.")
        event.students.remove(key)
        return event.seats_left()
