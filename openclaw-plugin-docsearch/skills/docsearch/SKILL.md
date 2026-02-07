# DocSearch - Documentation Finder

Search local markdown documentation efficiently.

## Usage

Use the `exec` tool to run the bundled `docsearch.py` script.

The script is located relative to this skill file.
Use `path/to/skill/docsearch.py` (resolved at runtime).

### Command

```bash
python3 ${skill_dir}/docsearch.py <term> --path <root_path> [options]
```

### Options

- `--context N`: Number of context lines (default: 2).
- `--limit N`: Max results (default: 10). Set 0 for unlimited.
- `--json`: Output valid JSON (useful for agents).
- `--all-langs`: Include translation folders (zh-CN, fr, etc.) which are ignored by default.

### Examples

**Search for "gateway" (limit 10, ignored langs):**
`python3 ${skill_dir}/docsearch.py "gateway" --path ./docs`

**Get JSON output for agent processing:**
`python3 ${skill_dir}/docsearch.py "API key" --path ./docs --json --limit 5`
