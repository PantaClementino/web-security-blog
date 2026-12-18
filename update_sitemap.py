#!/usr/bin/env python3
import xml.etree.ElementTree as ET
from datetime import datetime
import os

def update_sitemap():
    """Update sitemap.xml with new blog posts"""
    
    sitemap_file = 'sitemap.xml'
    base_url = 'https://pantaclementino.github.io/web-security-blog'
    
    # Load existing sitemap
    tree = ET.parse(sitemap_file)
    root = tree.getroot()
    
    # Get existing URLs
    existing_urls = set()
    for url in root.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}url'):
        loc = url.find('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')
        if loc is not None:
            existing_urls.add(loc.text)
    
    # Find all HTML files in blog directory
    blog_dir = 'blog'
    if os.path.exists(blog_dir):
        for filename in os.listdir(blog_dir):
            if filename.endswith('.html'):
                url = f"{base_url}/{blog_dir}/{filename}"
                
                # Add if not already in sitemap
                if url not in existing_urls:
                    url_elem = ET.SubElement(root, '{http://www.sitemaps.org/schemas/sitemap/0.9}url')
                    loc_elem = ET.SubElement(url_elem, '{http://www.sitemaps.org/schemas/sitemap/0.9}loc')
                    loc_elem.text = url
                    
                    lastmod_elem = ET.SubElement(url_elem, '{http://www.sitemaps.org/schemas/sitemap/0.9}lastmod')
                    lastmod_elem.text = datetime.now().strftime('%Y-%m-%d')
                    
                    changefreq_elem = ET.SubElement(url_elem, '{http://www.sitemaps.org/schemas/sitemap/0.9}changefreq')
                    changefreq_elem.text = 'weekly'
                    
                    priority_elem = ET.SubElement(url_elem, '{http://www.sitemaps.org/schemas/sitemap/0.9}priority')
                    priority_elem.text = '0.8'
                    
                    print(f"Added: {url}")
    
    # Save updated sitemap
    tree.write(sitemap_file, encoding='utf-8', xml_declaration=True)
    print(f"\nSitemap updated: {sitemap_file}")

if __name__ == '__main__':
    update_sitemap()
