from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class LibraryEvent:
    action: str
    book_id: int
    book_title: str


class Observer(Protocol):
    def update(self, event: LibraryEvent) -> None: ...


class Subject:
    def __init__(self) -> None:
        self._observers: list[Observer] = []

    def subscribe(self, observer: Observer) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def unsubscribe(self, observer: Observer) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, event: LibraryEvent) -> None:
        for observer in tuple(self._observers):
            observer.update(event)


class ConsoleNotifier:
    """Observer that presents lifecycle events to a CLI user."""

    def update(self, event: LibraryEvent) -> None:
        print(f"[notification] book {event.action}: #{event.book_id} {event.book_title}")


class InMemoryNotifier:
    """Useful observer for integrations and tests."""

    def __init__(self) -> None:
        self.events: list[LibraryEvent] = []

    def update(self, event: LibraryEvent) -> None:
        self.events.append(event)

