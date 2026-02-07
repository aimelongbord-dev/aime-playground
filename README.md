# OpenClaw Docs Searcher

A simple CLI tool to search through local markdown documentation files efficiently.
Designed to help developers quickly find relevant sections in large documentation folders.

## Features

- Recursive search in `.md` files.
- Keyword matching with context snippets.
- Colored output for better readability.
- Excludes common build folders (`node_modules`, `.git`).

## Usage

```bash
python3 docsearch.py <search_term> --path <path_to_docs>
```

Example:
```bash
python3 docsearch.py "gateway" --path ./docs
```

## Installation

No dependencies required (uses standard library).
Just clone and run.
