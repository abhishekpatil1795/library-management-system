# Disposable Database Behavior

The CLI opens a new connection for each command. Using `--database :memory:` therefore creates a fresh database per invocation; use a file path when multiple commands need to share catalog data.
