# 10 Python Automation Scripts That Save Hours Every Week

Automation is the key to productivity. In this article, I'll share 10 powerful Python scripts that have saved me countless hours of repetitive work.

## 1. File Organizer

Automatically organize files by type, date, or custom rules.

```python
import os
import shutil
from pathlib import Path

def organize_files(directory):
    """Organize files into folders by extension"""
    file_types = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
        'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.pptx'],
        'Videos': ['.mp4', '.avi', '.mov', '.mkv'],
        'Audio': ['.mp3', '.wav', '.flac', '.m4a'],
        'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz']
    }
    
    path = Path(directory)
    for file in path.iterdir():
        if file.is_file():
            for folder, extensions in file_types.items():
                if file.suffix.lower() in extensions:
                    dest = path / folder
                    dest.mkdir(exist_ok=True)
                    shutil.move(file, dest / file.name)
                    break

# Usage
organize_files('/path/to/messy/folder')
```

## 2. Bulk File Renamer

Rename hundreds of files with custom patterns.

```python
from pathlib import Path
import re

def bulk_rename(directory, pattern, replacement):
    """Rename files using regex pattern"""
    path = Path(directory)
    renamed = 0
    
    for file in path.iterdir():
        if file.is_file():
            new_name = re.sub(pattern, replacement, file.name)
            if new_name != file.name:
                file.rename(path / new_name)
                renamed += 1
    
    return renamed

# Example: Add prefix to all files
count = bulk_rename('/photos', r'^(.*)$', r'2024_\1')
print(f"Renamed {count} files")
```

## 3. CSV Merger

Combine multiple CSV files into one.

```python
import pandas as pd
from pathlib import Path

def merge_csv_files(directory, output_file):
    """Merge all CSV files in a directory"""
    path = Path(directory)
    csv_files = list(path.glob('*.csv'))
    
    if not csv_files:
        print("No CSV files found")
        return
    
    df_list = [pd.read_csv(file) for file in csv_files]
    merged = pd.concat(df_list, ignore_index=True)
    merged.to_csv(output_file, index=False)
    
    print(f"Merged {len(csv_files)} files into {output_file}")

# Usage
merge_csv_files('/data/reports', '/data/combined.csv')
```

## 4. Duplicate File Finder

Find and remove duplicate files.

```python
import hashlib
from pathlib import Path
from collections import defaultdict

def find_duplicates(directory):
    """Find duplicate files by content hash"""
    hashes = defaultdict(list)
    path = Path(directory)
    
    for file in path.rglob('*'):
        if file.is_file():
            file_hash = hashlib.md5(file.read_bytes()).hexdigest()
            hashes[file_hash].append(file)
    
    duplicates = {h: files for h, files in hashes.items() if len(files) > 1}
    return duplicates

# Usage
dups = find_duplicates('/photos')
for hash_val, files in dups.items():
    print(f"Duplicate group ({len(files)} files):")
    for f in files:
        print(f"  {f}")
```

## 5. Image Resizer

Batch resize images to specific dimensions.

```python
from PIL import Image
from pathlib import Path

def resize_images(directory, size=(800, 600)):
    """Resize all images in directory"""
    path = Path(directory)
    resized = 0
    
    for file in path.glob('*.*'):
        if file.suffix.lower() in ['.jpg', '.jpeg', '.png', '.gif']:
            try:
                with Image.open(file) as img:
                    img.thumbnail(size)
                    output = path / f"resized_{file.name}"
                    img.save(output)
                    resized += 1
            except Exception as e:
                print(f"Error processing {file}: {e}")
    
    print(f"Resized {resized} images")

# Usage
resize_images('/photos', (1920, 1080))
```

## 6. PDF Merger

Combine multiple PDFs into one document.

```python
from PyPDF2 import PdfMerger
from pathlib import Path

def merge_pdfs(directory, output_file):
    """Merge all PDF files in directory"""
    path = Path(directory)
    pdf_files = sorted(path.glob('*.pdf'))
    
    if not pdf_files:
        print("No PDF files found")
        return
    
    merger = PdfMerger()
    for pdf in pdf_files:
        merger.append(pdf)
    
    merger.write(output_file)
    merger.close()
    
    print(f"Merged {len(pdf_files)} PDFs into {output_file}")

# Usage
merge_pdfs('/reports', '/output/combined.pdf')
```

## 7. Email Sender

Send bulk emails with personalized content.

```python
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import pandas as pd

def send_bulk_emails(smtp_server, smtp_port, username, password, csv_file, subject, template):
    """Send personalized emails from CSV data"""
    df = pd.read_csv(csv_file)
    
    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(username, password)
        
        for _, row in df.iterrows():
            msg = MIMEMultipart()
            msg['From'] = username
            msg['To'] = row['email']
            msg['Subject'] = subject
            
            # Personalize template
            body = template.format(**row.to_dict())
            msg.attach(MIMEText(body, 'plain'))
            
            server.send_message(msg)
            print(f"Sent to {row['email']}")

# Usage
template = """
Hello {name},

Thank you for your purchase of {product}.

Best regards,
Your Company
"""

send_bulk_emails(
    'smtp.gmail.com', 587,
    'your@email.com', 'password',
    'customers.csv',
    'Thank You for Your Purchase',
    template
)
```

## 8. Data Backup Script

Automated backup with compression and rotation.

```python
import shutil
import datetime
from pathlib import Path
import gzip

def backup_directory(source_dir, backup_dir, keep_days=7):
    """Backup directory with compression and rotation"""
    source = Path(source_dir)
    backup = Path(backup_dir)
    backup.mkdir(exist_ok=True)
    
    # Create timestamped backup
    timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_name = f"backup_{timestamp}.tar.gz"
    backup_path = backup / backup_name
    
    # Create compressed archive
    shutil.make_archive(
        str(backup_path).replace('.tar.gz', ''),
        'gztar',
        source_dir
    )
    
    # Remove old backups
    cutoff = datetime.datetime.now() - datetime.timedelta(days=keep_days)
    for old_backup in backup.glob('backup_*.tar.gz'):
        if datetime.datetime.fromtimestamp(old_backup.stat().st_mtime) < cutoff:
            old_backup.unlink()
            print(f"Removed old backup: {old_backup.name}")
    
    print(f"Backup created: {backup_name}")

# Usage
backup_directory('/important/data', '/backups', keep_days=30)
```

## 9. Web Scraper

Extract data from websites ethically.

```python
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def scrape_website(url, output_file):
    """Scrape product data from website"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    products = []
    for item in soup.select('.product-card'):
        products.append({
            'name': item.select_one('.title').text.strip(),
            'price': item.select_one('.price').text.strip(),
            'url': item.select_one('a')['href']
        })
    
    df = pd.DataFrame(products)
    df.to_csv(output_file, index=False)
    print(f"Scraped {len(products)} products")

# Usage (with rate limiting)
for page in range(1, 6):
    scrape_website(f'https://example.com/products?page={page}', f'products_page_{page}.csv')
    time.sleep(2)  # Be respectful
```

## 10. System Monitor

Monitor system resources and send alerts.

```python
import psutil
import smtplib
from email.mime.text import MIMEText
import time

def monitor_system(threshold_cpu=80, threshold_memory=80, check_interval=60):
    """Monitor system resources and alert on high usage"""
    while True:
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        
        if cpu_percent > threshold_cpu or memory.percent > threshold_memory:
            alert = f"""
ALERT: High System Usage

CPU: {cpu_percent}%
Memory: {memory.percent}%

Time: {datetime.datetime.now()}
            """
            send_alert(alert)
        
        time.sleep(check_interval)

def send_alert(message):
    """Send alert email"""
    msg = MIMEText(message)
    msg['Subject'] = 'System Alert: High Resource Usage'
    msg['From'] = 'monitor@yourcompany.com'
    msg['To'] = 'admin@yourcompany.com'
    
    with smtplib.SMTP('smtp.yourcompany.com', 587) as server:
        server.starttls()
        server.login('monitor@yourcompany.com', 'password')
        server.send_message(msg)

# Usage
monitor_system(threshold_cpu=80, threshold_memory=80)
```

## Get the Complete Toolkit

These 10 scripts are just a sample. My **Python Automation Toolkit** includes 9 production-ready scripts with:

- ✅ Comprehensive error handling
- ✅ Detailed documentation
- ✅ Configuration files
- ✅ Logging support
- ✅ Ready to use in production

**Get instant access for just €12:**
[Download Python Automation Toolkit](https://pantaclementino.github.io/web-security-blog/products.html)

## Conclusion

Automation saves time and reduces errors. Start with these scripts and customize them for your needs. The key is to identify repetitive tasks and automate them systematically.

What automation scripts do you use? Share in the comments below!

---

*Tags: #Python #Automation #Productivity #Programming #Tutorial*
