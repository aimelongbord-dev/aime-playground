# DocSearch - Documentation Finder

Search local markdown documentation efficiently.

## Usage

Use the `exec` tool to run the bundled `docsearch.py` script.

The script is located relative to this skill file.
Use `path/to/skill/docsearch.py` (resolved at runtime).

### Command

```bash
python3 ${skill_dir}/docsearch.py <term> --path <root_path> [--context N]
```

Where:
- `${skill_dir}`: The directory containing this SKILL.md (e.g., `skills/docsearch`).
- `<term>`: The search string (regex supported).
- `<root_path>`: The directory to search recursively.
- `--context N`: Number of context lines (default: 2).

### Examples

**Search for "gateway" in ./docs:**
`python3 ${skill_dir}/docsearch.py "gateway" --path ./docs`

**Search case-insensitive (default):**
`python3 ${skill_dir}/docsearch.py "API key" --path ~/projects/my-docs`
