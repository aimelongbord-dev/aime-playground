#!/usr/bin/env python3
import os
import sys
import argparse
import re
import json

# ANSI colors
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

    @staticmethod
    def disable():
        Colors.HEADER = ''
        Colors.OKBLUE = ''
        Colors.OKGREEN = ''
        Colors.WARNING = ''
        Colors.FAIL = ''
        Colors.ENDC = ''
        Colors.BOLD = ''
        Colors.UNDERLINE = ''

IGNORE_LANGS = ['zh-CN', 'zh-TW', 'fr', 'es', 'de', 'ja', 'ko', 'ru', 'pt-BR', 'it']

def find_nearest_header(lines, current_idx):
    """Find the nearest markdown header above the current line."""
    for i in range(current_idx, -1, -1):
        line = lines[i].strip()
        if line.startswith('#'):
            return line
    return None

def search_files(path, term, context_lines=2, ignore_case=True, limit=None, ignore_langs=True, json_mode=False):
    """Search for a term in all markdown files recursively."""
    results = []
    
    # Compile regex for efficient searching
    flags = re.IGNORECASE if ignore_case else 0
    try:
        pattern = re.compile(re.escape(term), flags)
    except re.error as e:
        if not json_mode:
            print(f"{Colors.FAIL}Error compiling regex: {e}{Colors.ENDC}", file=sys.stderr)
        return []

    count = 0

    # Walk directory
    for root, dirs, files in os.walk(path):
        # Skip common ignored dirs
        dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', '__pycache__', '.idea', '.vscode']]
        
        # Language filtering
        if ignore_langs:
            dirs[:] = [d for d in dirs if d not in IGNORE_LANGS]

        for file in files:
            if limit and count >= limit:
                return results

            if file.endswith('.md'):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()
                        
                    for i, line in enumerate(lines):
                        if limit and count >= limit:
                            break

                        if pattern.search(line):
                            count += 1
                            
                            # Found a match! Get context
                            start_idx = max(0, i - context_lines)
                            end_idx = min(len(lines), i + context_lines + 1)
                            
                            snippet_lines = []
                            for idx in range(start_idx, end_idx):
                                line_content = lines[idx].rstrip()
                                if json_mode:
                                    snippet_lines.append(line_content)
                                else:
                                    if idx == i:
                                        # Highlight match line
                                        snippet_lines.append(f"{Colors.BOLD}{Colors.OKGREEN}> {idx+1}: {line_content}{Colors.ENDC}")
                                    else:
                                        snippet_lines.append(f"  {idx+1}: {line_content}")
                            
                            header = find_nearest_header(lines, i)
                            
                            match_data = {
                                'file': os.path.relpath(file_path, start=path),
                                'line': i + 1,
                                'header': header,
                                'snippet': '\n'.join(snippet_lines) if not json_mode else snippet_lines
                            }
                            results.append(match_data)
                            
                except Exception as e:
                    if not json_mode:
                        print(f"{Colors.WARNING}Skipping {file}: {e}{Colors.ENDC}", file=sys.stderr)

    return results

def main():
    parser = argparse.ArgumentParser(description="Search markdown documentation efficiently.")
    parser.add_argument("term", help="Search term or phrase")
    parser.add_argument("--path", "-p", default=".", help="Root path to search (default: current dir)")
    parser.add_argument("--context", "-c", type=int, default=2, help="Lines of context around match")
    parser.add_argument("--limit", "-l", type=int, default=10, help="Max results (default: 10). Set 0 for unlimited.")
    parser.add_argument("--json", action="store_true", help="Output results as JSON")
    parser.add_argument("--all-langs", action="store_true", help="Do not ignore language folders (zh-CN, etc.)")
    
    args = parser.parse_args()
    
    if args.json:
        Colors.disable()

    # Expand path if user provides ~ or env vars
    search_path = os.path.expanduser(os.path.expandvars(args.path))
    
    if not os.path.exists(search_path):
        if args.json:
            print(json.dumps({"error": f"Path '{search_path}' does not exist"}))
        else:
            print(f"{Colors.FAIL}Error: Path '{search_path}' does not exist.{Colors.ENDC}")
        sys.exit(1)

    if not args.json:
        print(f"{Colors.HEADER}Searching for '{args.term}' in {search_path}...{Colors.ENDC}")
        print("-" * 60)
    
    limit = args.limit if args.limit > 0 else None
    
    hits = search_files(
        search_path, 
        args.term, 
        context_lines=args.context, 
        limit=limit,
        ignore_langs=not args.all_langs,
        json_mode=args.json
    )
    
    if args.json:
        print(json.dumps(hits, indent=2))
    else:
        if not hits:
            print(f"{Colors.WARNING}No matches found.{Colors.ENDC}")
        else:
            for hit in hits:
                header_info = f" [{hit['header']}]" if hit['header'] else ""
                print(f"{Colors.OKBLUE}File: {hit['file']} (Line {hit['line']}){Colors.ENDC}{Colors.BOLD}{header_info}{Colors.ENDC}")
                print(hit['snippet'])
                print("-" * 40)
            
            print(f"{Colors.HEADER}Found {len(hits)} matches.{Colors.ENDC}")

if __name__ == "__main__":
    main()
