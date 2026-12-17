#!/usr/bin/env python3
"""
Web Security Scanner - Bug Bounty Tool
Ferramenta para identificar vulnerabilidades comuns em aplicações web
"""

import requests
import re
import json
from urllib.parse import urlparse, urljoin
from concurrent.futures import ThreadPoolExecutor
import argparse

class SecurityScanner:
    def __init__(self, target_url, output_file=None):
        self.target = target_url
        self.domain = urlparse(target_url).netloc
        self.results = {
            'target': target_url,
            'vulnerabilities': [],
            'info': []
        }
        self.output_file = output_file
        
    def log(self, msg, level='INFO'):
        print(f"[{level}] {msg}")
        if level == 'VULN':
            self.results['vulnerabilities'].append(msg)
        else:
            self.results['info'].append(msg)
    
    def check_xss(self, url):
        """Testa XSS refletido"""
        payloads = [
            "<script>alert('XSS')</script>",
            "'\"><script>alert('XSS')</script>",
            "<img src=x onerror=alert('XSS')>",
        ]
        
        for payload in payloads:
            try:
                test_url = f"{url}{payload}"
                response = requests.get(test_url, timeout=5, allow_redirects=False)
                if payload in response.text:
                    self.log(f"XSS Reflected found at: {url}", 'VULN')
                    return True
            except:
                pass
        return False
    
    def check_sql_injection(self, url):
        """Testa SQL Injection básico"""
        payloads = ["'", "' OR '1'='1", "admin'--", "1' OR '1'='1"]
        
        for payload in payloads:
            try:
                test_url = f"{url}{payload}"
                response = requests.get(test_url, timeout=5)
                # Detecta erros de SQL
                sql_errors = [
                    "SQL syntax",
                    "mysql_fetch",
                    "You have an error in your SQL syntax",
                    "Unclosed quotation mark"
                ]
                for error in sql_errors:
                    if error in response.text:
                        self.log(f"Possible SQL Injection at: {url}", 'VULN')
                        return True
            except:
                pass
        return False
    
    def check_open_redirect(self, url):
        """Testa Open Redirect"""
        payloads = [
            "redirect=http://evil.com",
            "url=http://evil.com",
            "next=http://evil.com",
        ]
        
        for payload in payloads:
            try:
                test_url = f"{url}?{payload}"
                response = requests.get(test_url, timeout=5, allow_redirects=False)
                if response.status_code in [301, 302]:
                    location = response.headers.get('Location', '')
                    if 'evil.com' in location:
                        self.log(f"Open Redirect found at: {url}", 'VULN')
                        return True
            except:
                pass
        return False
    
    def check_sensitive_files(self):
        """Verifica arquivos sensíveis expostos"""
        sensitive_paths = [
            '/.env',
            '/robots.txt',
            '/sitemap.xml',
            '/.git/config',
            '/wp-config.php',
            '/config.php',
            '/.htaccess',
            '/backup.sql',
            '/database.sql',
        ]
        
        for path in sensitive_paths:
            try:
                url = urljoin(self.target, path)
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    self.log(f"Sensitive file accessible: {path}", 'VULN')
            except:
                pass
    
    def scan(self):
        """Executa scan completo"""
        self.log(f"Starting security scan on {self.target}")
        
        # Verifica arquivos sensíveis
        self.check_sensitive_files()
        
        # Testa endpoints comuns
        common_endpoints = ['/', '/login', '/admin', '/api', '/user']
        
        for endpoint in common_endpoints:
            url = urljoin(self.target, endpoint)
            self.check_xss(url)
            self.check_sql_injection(url)
            self.check_open_redirect(url)
        
        # Salva resultados
        if self.output_file:
            with open(self.output_file, 'w') as f:
                json.dump(self.results, f, indent=2)
            self.log(f"Results saved to {self.output_file}")
        
        return self.results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Web Security Scanner')
    parser.add_argument('url', help='Target URL to scan')
    parser.add_argument('-o', '--output', help='Output file (JSON)')
    
    args = parser.parse_args()
    
    scanner = SecurityScanner(args.url, args.output)
    results = scanner.scan()
    
    print(f"\n=== Scan Complete ===")
    print(f"Vulnerabilities found: {len(results['vulnerabilities'])}")
    for vuln in results['vulnerabilities']:
        print(f"  - {vuln}")
