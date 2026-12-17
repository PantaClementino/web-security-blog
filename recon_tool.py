#!/usr/bin/env python3
"""
Automated Recon Tool for Bug Bounty
Ferramenta de reconhecimento automatizado para bug bounty
"""

import requests
import json
import re
from urllib.parse import urlparse
import socket
import dns.resolver
import argparse
import time
from datetime import datetime

class ReconTool:
    def __init__(self, domain, output_dir='.'):
        self.domain = domain
        self.output_dir = output_dir
        self.results = {
            'domain': domain,
            'timestamp': datetime.now().isoformat(),
            'subdomains': [],
            'ports': [],
            'technologies': [],
            'endpoints': []
        }
    
    def log(self, msg):
        print(f"[{time.strftime('%H:%M:%S')}] {msg}")
    
    def find_subdomains(self):
        """Descobre subdomínios usando wordlist"""
        self.log(f"Finding subdomains for {self.domain}...")
        
        subdomains = [
            'www', 'mail', 'api', 'dev', 'staging', 'admin', 'test',
            'beta', 'prod', 'uat', 'demo', 'portal', 'app', 'web',
            'cdn', 'static', 'assets', 'media', 'img', 'files',
            'auth', 'login', 'register', 'dashboard', 'panel',
            'blog', 'news', 'shop', 'store', 'pay', 'payment'
        ]
        
        found = []
        for sub in subdomains:
            full_domain = f"{sub}.{self.domain}"
            try:
                ip = socket.gethostbyname(full_domain)
                found.append({'subdomain': full_domain, 'ip': ip})
                self.log(f"  Found: {full_domain} -> {ip}")
            except socket.gaierror:
                pass
        
        self.results['subdomains'] = found
        return found
    
    def detect_technologies(self):
        """Detecta tecnologias usadas no site"""
        self.log(f"Detecting technologies for {self.domain}...")
        
        url = f"https://{self.domain}"
        techs = []
        
        try:
            response = requests.get(url, timeout=10, allow_redirects=True)
            headers = response.headers
            
            # Detecta servidor
            server = headers.get('Server', '')
            if server:
                techs.append(f"Server: {server}")
            
            # Detecta frameworks por headers
            if 'X-Powered-By' in headers:
                techs.append(f"Powered by: {headers['X-Powered-By']}")
            
            # Detecta por cookies
            cookies = headers.get('Set-Cookie', '')
            if 'PHPSESSID' in cookies:
                techs.append("PHP detected")
            if 'JSESSIONID' in cookies:
                techs.append("Java detected")
            if 'ASP.NET' in cookies:
                techs.append("ASP.NET detected")
            
            # Detecta por conteúdo HTML
            content = response.text.lower()
            if 'wordpress' in content:
                techs.append("WordPress detected")
            if 'react' in content:
                techs.append("React detected")
            if 'vue' in content:
                techs.append("Vue.js detected")
            if 'angular' in content:
                techs.append("Angular detected")
            
            # Detecta WAF
            waf_signatures = {
                'cloudflare': 'Cloudflare',
                'akamai': 'Akamai',
                'incapsula': 'Incapsula',
                'sucuri': 'Sucuri'
            }
            
            for sig, name in waf_signatures.items():
                if sig in str(headers).lower():
                    techs.append(f"WAF: {name}")
            
            self.log(f"  Technologies found: {len(techs)}")
            for tech in techs:
                self.log(f"    - {tech}")
            
        except Exception as e:
            self.log(f"  Error: {e}")
        
        self.results['technologies'] = techs
        return techs
    
    def find_endpoints(self):
        """Encontra endpoints comuns"""
        self.log(f"Finding common endpoints for {self.domain}...")
        
        common_paths = [
            '/api', '/api/v1', '/api/v2', '/graphql',
            '/admin', '/dashboard', '/login', '/register',
            '/.well-known/security.txt', '/robots.txt',
            '/sitemap.xml', '/.git/config', '/.env',
            '/swagger.json', '/openapi.json', '/api-docs'
        ]
        
        found = []
        for path in common_paths:
            url = f"https://{self.domain}{path}"
            try:
                response = requests.get(url, timeout=5, allow_redirects=False)
                if response.status_code in [200, 301, 302, 403]:
                    found.append({
                        'path': path,
                        'status': response.status_code,
                        'url': url
                    })
                    self.log(f"  {response.status_code} - {path}")
            except:
                pass
        
        self.results['endpoints'] = found
        return found
    
    def check_security_headers(self):
        """Verifica headers de segurança"""
        self.log(f"Checking security headers for {self.domain}...")
        
        url = f"https://{self.domain}"
        security_headers = {
            'Strict-Transport-Security': 'HSTS',
            'Content-Security-Policy': 'CSP',
            'X-Frame-Options': 'Clickjacking protection',
            'X-Content-Type-Options': 'MIME sniffing protection',
            'X-XSS-Protection': 'XSS protection',
            'Referrer-Policy': 'Referrer policy'
        }
        
        missing = []
        try:
            response = requests.get(url, timeout=10)
            headers = response.headers
            
            for header, description in security_headers.items():
                if header not in headers:
                    missing.append(description)
                    self.log(f"  Missing: {description}")
                else:
                    self.log(f"  Present: {description}")
            
        except Exception as e:
            self.log(f"  Error: {e}")
        
        return missing
    
    def run_full_recon(self):
        """Executa reconhecimento completo"""
        self.log(f"=== Starting full recon on {self.domain} ===\n")
        
        self.find_subdomains()
        print()
        self.detect_technologies()
        print()
        self.find_endpoints()
        print()
        self.check_security_headers()
        
        # Salva resultados
        output_file = f"{self.output_dir}/{self.domain}_recon.json"
        with open(output_file, 'w') as f:
            json.dump(self.results, f, indent=2)
        
        self.log(f"\n=== Recon complete ===")
        self.log(f"Results saved to {output_file}")
        
        return self.results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Automated Recon Tool')
    parser.add_argument('domain', help='Target domain')
    parser.add_argument('-o', '--output', default='.', help='Output directory')
    
    args = parser.parse_args()
    
    recon = ReconTool(args.domain, args.output)
    recon.run_full_recon()
