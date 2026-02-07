#!/usr/bin/env python3
import os
import sys
import argparse
import re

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

def search_files(path, term, context_lines=2, ignore_case=True):
    """Search for a term in all markdown files recursively."""
    results = []
    
    # Compile regex for efficient searching
    flags = re.IGNORECASE if ignore_case else 0
    try:
        pattern = re.compile(re.escape(term), flags)
    except re.error as e:
        print(f"{Colors.FAIL}Error compiling regex: {e}{Colors.ENDC}")
        return

    # Walk directory
    for root, dirs, files in os.walk(path):
        # Skip common ignored dirs
        dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', '__pycache__', '.idea', '.vscode']]
        
        for file in files:
            if file.endswith('.md'):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        lines = f.readlines()
                        
                    for i, line in enumerate(lines):
                        if pattern.search(line):
                            # Found a match! Get context
                            start_idx = max(0, i - context_lines)
                            end_idx = min(len(lines), i + context_lines + 1)
                            
                            snippet = []
                            for idx in range(start_idx, end_idx):
                                line_content = lines[idx].rstrip()
                                if idx == i:
                                    # Highlight match line
                                    snippet.append(f"{Colors.BOLD}{Colors.OKGREEN}> {idx+1}: {line_content}{Colors.ENDC}")
                                else:
                                    snippet.append(f"  {idx+1}: {line_content}")
                            
                            results.append({
                                'file': os.path.relpath(file_path, start=path), # Relative path for privacy/cleanliness
                                'line': i + 1,
                                'snippet': '\n'.join(snippet)
                            })
                            
                except Exception as e:
                    print(f"{Colors.WARNING}Skipping {file}: {e}{Colors.ENDC}")

    return results

def main():
    parser = argparse.ArgumentParser(description="Search markdown documentation efficiently.")
    parser.add_argument("term", help="Search term or phrase")
    parser.add_argument("--path", "-p", default=".", help="Root path to search (default: current dir)")
    parser.add_argument("--context", "-c", type=int, default=2, help="Lines of context around match")
    
    args = parser.parse_args()
    
    # Expand path if user provides ~ or env vars
    search_path = os.path.expanduser(os.path.expandvars(args.path))
    
    if not os.path.exists(search_path):
        print(f"{Colors.FAIL}Error: Path '{search_path}' does not exist.{Colors.ENDC}")
        sys.exit(1)

    print(f"{Colors.HEADER}Searching for '{args.term}' in {search_path}...{Colors.ENDC}")
    print("-" * 60)
    
    hits = search_files(search_path, args.term, context_lines=args.context)
    
    if not hits:
        print(f"{Colors.WARNING}No matches found.{Colors.ENDC}")
    else:
        for hit in hits:
            print(f"{Colors.OKBLUE}File: {hit['file']} (Line {hit['line']}){Colors.ENDC}")
            print(hit['snippet'])
            print("-" * 40)
        
        print(f"{Colors.HEADER}Found {len(hits)} matches.{Colors.ENDC}")

if __name__ == "__main__":
    main()
