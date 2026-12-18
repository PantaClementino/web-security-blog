#!/usr/bin/env python3
"""
CSV Processor - Process large CSV files efficiently
Usage: python csv_processor.py input.csv output.csv
"""
import pandas as pd
import sys

def process_csv(input_file, output_file):
    print(f"Reading {input_file}...")
    df = pd.read_csv(input_file)
    print(f"Loaded {len(df)} rows")
    
    # Remove duplicates
    before = len(df)
    df = df.drop_duplicates()
    print(f"Removed {before - len(df)} duplicates")
    
    # Remove nulls
    before = len(df)
    df = df.dropna()
    print(f"Removed {before - len(df)} null rows")
    
    # Clean string columns
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip().str.lower()
    
    # Save
    df.to_csv(output_file, index=False)
    print(f"Saved {len(df)} rows to {output_file}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python csv_processor.py input.csv output.csv")
        sys.exit(1)
    
    process_csv(sys.argv[1], sys.argv[2])
