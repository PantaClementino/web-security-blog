#!/usr/bin/env python3
"""
File Renamer - Batch rename files in a directory
Usage: python file_renamer.py /path/to/files --pattern "old" --replace "new"
"""
import os
import argparse
from pathlib import Path

def batch_rename(directory, pattern, replacement, dry_run=False):
    path = Path(directory)
    if not path.exists():
        print(f"Error: Directory {directory} does not exist")
        return
    
    renamed_count = 0
    for file in path.iterdir():
        if file.is_file() and pattern in file.name:
            new_name = file.name.replace(pattern, replacement)
            new_path = file.parent / new_name
            
            if dry_run:
                print(f"[DRY RUN] Would rename: {file.name} -> {new_name}")
            else:
                file.rename(new_path)
                print(f"Renamed: {file.name} -> {new_name}")
            renamed_count += 1
    
    print(f"\nTotal files renamed: {renamed_count}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Batch rename files")
    parser.add_argument("directory", help="Directory containing files")
    parser.add_argument("--pattern", required=True, help="Pattern to find")
    parser.add_argument("--replace", required=True, help="Replacement string")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be done")
    
    args = parser.parse_args()
    batch_rename(args.directory, args.pattern, args.replace, args.dry_run)
