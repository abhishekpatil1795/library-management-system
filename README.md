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

Each command opens a new connection. A later `list` command with
`:memory:` starts with an empty database. To keep the same books across
commands without changing `library.db`, use a separate file from the same
working directory.

```powershell
python -m library_management --database demo.db add --title "Dune" --author "Frank Herbert"
python -m library_management --database demo.db list
```

Use the ID shown by `list` for updates and deletions in that database.

## Test

```powershell
python -m unittest discover -s tests -v
```

