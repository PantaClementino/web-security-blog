#!/usr/bin/env python3
"""
Web Scraper - Extract data from multiple pages
Usage: python web_scraper.py --url "https://example.com" --pages 10
"""
import requests
from bs4 import BeautifulSoup
import time
import argparse

def scrape_pages(base_url, num_pages, delay=1):
    all_data = []
    
    for page in range(1, num_pages + 1):
        url = f"{base_url}?page={page}"
        print(f"Scraping page {page}/{num_pages}: {url}")
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract items (customize selector for your target site)
            items = soup.find_all('div', class_='item')
            for item in items:
                text = item.get_text(strip=True)
                if text:
                    all_data.append(text)
            
            print(f"  Found {len(items)} items")
            time.sleep(delay)
            
        except Exception as e:
            print(f"  Error: {e}")
    
    print(f"\nTotal items scraped: {len(all_data)}")
    return all_data

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Web scraper")
    parser.add_argument("--url", required=True, help="Base URL to scrape")
    parser.add_argument("--pages", type=int, default=10, help="Number of pages")
    parser.add_argument("--delay", type=float, default=1, help="Delay between requests")
    
    args = parser.parse_args()
    data = scrape_pages(args.url, args.pages, args.delay)
