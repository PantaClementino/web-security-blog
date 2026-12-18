#!/usr/bin/env python3
"""
Backup Script - Create timestamped backups of directories
Usage: python backup_script.py /source/dir /backup/dir
"""
import shutil
import os
from datetime import datetime
import argparse

def create_backup(source, destination):
    if not os.path.exists(source):
        print(f"Error: Source directory {source} does not exist")
        return
    
    if not os.path.exists(destination):
        os.makedirs(destination)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    source_name = os.path.basename(source)
    backup_name = f"{source_name}_{timestamp}"
    backup_path = os.path.join(destination, backup_name)
    
    print(f"Creating backup: {backup_path}.zip")
    shutil.make_archive(backup_path, 'zip', source)
    print(f"Backup created successfully!")
    
    # Show backup size
    size_mb = os.path.getsize(f"{backup_path}.zip") / (1024 * 1024)
    print(f"Backup size: {size_mb:.2f} MB")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create backups")
    parser.add_argument("source", help="Source directory to backup")
    parser.add_argument("destination", help="Destination directory for backups")
    
    args = parser.parse_args()
    create_backup(args.source, args.destination)
