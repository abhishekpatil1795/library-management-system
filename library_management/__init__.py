"""Library management system and design-pattern examples."""

from .database import DatabaseConnection
from .factory import BookFactory
from .models import Book
from .service import LibraryService

__all__ = ["Book", "BookFactory", "DatabaseConnection", "LibraryService"]

