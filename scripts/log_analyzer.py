#!/usr/bin/env python3
"""
Log Analyzer - Parse and analyze log files
Usage: python log_analyzer.py logfile.log
"""
import re
from collections import Counter
import argparse

def analyze_log(log_file):
    errors = []
    warnings = []
    total_lines = 0
    
    print(f"Analyzing {log_file}...")
    
    with open(log_file, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            total_lines += 1
            
            if 'ERROR' in line.upper():
                errors.append(line.strip())
            elif 'WARNING' in line.upper():
                warnings.append(line.strip())
    
    print(f"\nTotal lines: {total_lines}")
    print(f"Errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    
    if errors:
        print("\nTop 10 errors:")
        error_counts = Counter(errors)
        for error, count in error_counts.most_common(10):
            print(f"  {count}x: {error[:100]}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze log files")
    parser.add_argument("logfile", help="Log file to analyze")
    
    args = parser.parse_args()
    analyze_log(args.logfile)
