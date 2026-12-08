# Library Management System

A small, dependency-free Python library management system demonstrating three design patterns:

- **Factory**: `BookFactory` validates and creates `Book` objects from command/API data.
- **Observer**: `LibraryService` publishes book lifecycle events to notification observers.
- **Singleton**: `DatabaseConnection` owns the SQLite connection used by the repository.

## Run

```powershell
python -m library_management --help
python -m library_management add --title "Dune" --author "Frank Herbert" --year 1965 --isbn 9780441013593
python -m library_management list
python -m library_management update 1 --title "Dune Messiah"
python -m library_management delete 1
```

The CLI uses `library.db` by default for persistence. Use `--database :memory:` before the subcommand for a disposable session:

```powershell
python -m library_management --database :memory: add --title "Dune" --author "Frank Herbert"
```

## Test

```powershell
python -m unittest discover -s tests -v
```

