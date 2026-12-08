import sqlite3
from threading import Lock


class DatabaseConnection:
    """Thread-safe Singleton wrapper around a SQLite connection."""

    _instance = None
    _lock = Lock()

    def __new__(cls, database: str = ":memory:"):
        with cls._lock:
            if cls._instance is None:
                instance = super().__new__(cls)
                instance._initialise(database)
                cls._instance = instance
            elif database != cls._instance.database:
                raise RuntimeError(
                    f"DatabaseConnection already configured for {cls._instance.database!r}"
                )
            return cls._instance

    def _initialise(self, database: str) -> None:
        self.database = database
        self.connection = sqlite3.connect(database, check_same_thread=False)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER,
                isbn TEXT UNIQUE
            )
        """)
        self.connection.commit()

    def close(self) -> None:
        self.connection.close()

    @classmethod
    def reset_for_tests(cls) -> None:
        """Dispose of the singleton; intended for isolated test fixtures."""
        with cls._lock:
            if cls._instance is not None:
                cls._instance.close()
                cls._instance = None

