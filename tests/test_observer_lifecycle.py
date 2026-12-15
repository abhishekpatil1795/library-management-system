import unittest

from library_management.observer import InMemoryNotifier, LibraryEvent, Subject


class ObserverLifecycleTests(unittest.TestCase):
    def test_self_removal_does_not_skip_the_next_listener(self):
        subject = Subject()

        class Once(InMemoryNotifier):
            def update(self, event):
                super().update(event)
                subject.unsubscribe(self)

        once = Once()
        persistent = InMemoryNotifier()
        subject.subscribe(once)
        subject.subscribe(persistent)
        subject.subscribe(persistent)
        first = LibraryEvent("created", 1, "Draft")
        second = LibraryEvent("updated", 1, "Final")
        subject.notify(first)
        subject.notify(second)
        self.assertEqual(once.events, [first])
        self.assertEqual(persistent.events, [first, second])
