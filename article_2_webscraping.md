# Complete Guide to Web Scraping with Python

Web scraping is a powerful skill that allows you to extract data from websites automatically. In this comprehensive guide, you'll learn how to build robust scrapers that respect website policies and handle real-world challenges.

## Understanding Web Scraping Ethics

Before we dive into code, let's establish the ethical boundaries:

1. **Always check robots.txt** - Respect website rules
2. **Rate limit your requests** - Don't overload servers
3. **Identify your scraper** - Use proper User-Agent
4. **Cache responses** - Avoid redundant requests
5. **Check terms of service** - Some sites prohibit scraping

## Setting Up Your Environment

```bash
pip install requests beautifulsoup4 pandas lxml
```

## Basic Web Scraping

### Example 1: Scraping Product Data

```python
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

class ProductScraper:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def scrape_page(self, page_num):
        """Scrape a single page of products"""
        url = f"{self.base_url}?page={page_num}"
        
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            products = []
            
            for item in soup.select('.product-card'):
                product = {
                    'name': item.select_one('.title').text.strip(),
                    'price': item.select_one('.price').text.strip(),
                    'rating': item.select_one('.rating').text.strip() if item.select_one('.rating') else 'N/A',
                    'url': item.select_one('a')['href']
                }
                products.append(product)
            
            return products
        
        except requests.RequestException as e:
            print(f"Error scraping page {page_num}: {e}")
            return []
    
    def scrape_all_pages(self, max_pages=10):
        """Scrape multiple pages with rate limiting"""
        all_products = []
        
        for page in range(1, max_pages + 1):
            print(f"Scraping page {page}...")
            products = self.scrape_page(page)
            
            if not products:
                print(f"No products found on page {page}, stopping")
                break
            
            all_products.extend(products)
            time.sleep(2)  # Rate limiting
        
        return all_products

# Usage
scraper = ProductScraper('https://example.com/products')
products = scraper.scrape_all_pages(max_pages=5)

# Save to CSV
df = pd.DataFrame(products)
df.to_csv('products.csv', index=False)
print(f"Scraped {len(products)} products")
```

## Advanced Techniques

### Handling JavaScript-Rendered Content

Some websites load content dynamically with JavaScript. For these, use Selenium:

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def scrape_dynamic_content(url):
    """Scrape JavaScript-rendered content"""
    driver = webdriver.Chrome()
    
    try:
        driver.get(url)
        
        # Wait for content to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, 'product-card'))
        )
        
        # Scroll to load more content
        last_height = driver.execute_script("return document.body.scrollHeight")
        
        while True:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            new_height = driver.execute_script("return document.body.scrollHeight")
            
            if new_height == last_height:
                break
            last_height = new_height
        
        # Extract data
        products = []
        for item in driver.find_elements(By.CLASS_NAME, 'product-card'):
            products.append({
                'name': item.find_element(By.CLASS_NAME, 'title').text,
                'price': item.find_element(By.CLASS_NAME, 'price').text
            })
        
        return products
    
    finally:
        driver.quit()

# Usage
products = scrape_dynamic_content('https://example.com/dynamic')
```

### Handling Pagination

```python
def scrape_with_pagination(start_url, max_pages=100):
    """Scrape paginated content"""
    products = []
    current_url = start_url
    page = 1
    
    while current_url and page <= max_pages:
        print(f"Scraping page {page}: {current_url}")
        
        response = requests.get(current_url)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract products
        for item in soup.select('.product-card'):
            products.append({
                'name': item.select_one('.title').text.strip(),
                'price': item.select_one('.price').text.strip()
            })
        
        # Find next page link
        next_link = soup.select_one('.next-page a')
        if next_link:
            current_url = next_link['href']
            page += 1
            time.sleep(2)
        else:
            break
    
    return products
```

### Extracting Tables

```python
def extract_tables(url):
    """Extract all tables from a webpage"""
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    tables = []
    for table in soup.select('table'):
        headers = [th.text.strip() for th in table.select('thead th')]
        
        rows = []
        for tr in table.select('tbody tr'):
            row = [td.text.strip() for td in tr.select('td')]
            rows.append(row)
        
        df = pd.DataFrame(rows, columns=headers)
        tables.append(df)
    
    return tables

# Usage
tables = extract_tables('https://example.com/data')
for i, df in enumerate(tables):
    df.to_csv(f'table_{i}.csv', index=False)
```

## Error Handling and Resilience

```python
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def create_robust_session():
    """Create a session with retry logic"""
    session = requests.Session()
    
    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["HEAD", "GET", "OPTIONS"]
    )
    
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    
    return session

# Usage
session = create_robust_session()
response = session.get('https://example.com', timeout=10)
```

## Data Cleaning

```python
import re

def clean_scraped_data(products):
    """Clean and normalize scraped data"""
    cleaned = []
    
    for product in products:
        # Clean price
        price_text = product.get('price', '0')
        price = float(re.sub(r'[^\d.]', '', price_text))
        
        # Clean name
        name = product.get('name', '').strip()
        name = re.sub(r'\s+', ' ', name)  # Remove extra whitespace
        
        cleaned.append({
            'name': name,
            'price': price,
            'url': product.get('url', '')
        })
    
    return cleaned
```

## Caching Responses

```python
from functools import lru_cache
import hashlib

@lru_cache(maxsize=100)
def cached_request(url):
    """Cache GET requests to avoid redundant calls"""
    response = requests.get(url, timeout=10)
    return response.content

def scrape_with_cache(urls):
    """Scrape multiple URLs with caching"""
    results = []
    
    for url in urls:
        content = cached_request(url)
        soup = BeautifulSoup(content, 'html.parser')
        # Process content...
        results.append(soup)
    
    return results
```

## Best Practices Summary

1. **Always use rate limiting** - `time.sleep(2)` between requests
2. **Handle exceptions** - Network errors, timeouts, missing elements
3. **Use sessions** - Reuse connections for efficiency
4. **Cache responses** - Avoid redundant requests
5. **Validate data** - Clean and normalize scraped data
6. **Respect robots.txt** - Check before scraping
7. **Identify your scraper** - Use descriptive User-Agent
8. **Store data properly** - Use databases or structured files

## Get the Complete Web Scraping Toolkit

This guide covers the basics, but my **Web Scraping Toolkit** includes 15 production-ready scripts with:

- ✅ Advanced error handling
- ✅ Proxy rotation support
- ✅ CAPTCHA handling strategies
- ✅ Database integration
- ✅ Scheduling and automation
- ✅ Complete documentation

**Get instant access for just €15:**
[Download Web Scraping Toolkit](https://pantaclementino.github.io/web-security-blog/products.html)

## Conclusion

Web scraping is a valuable skill, but it must be done ethically and responsibly. Start with simple scrapers, handle errors gracefully, and always respect website policies.

What websites do you want to scrape? Share your use cases in the comments!

---

*Tags: #Python #WebScraping #DataExtraction #Automation #Tutorial*
