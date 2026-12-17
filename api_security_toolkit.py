#!/usr/bin/env python3
"""
API Security Testing Toolkit
Ferramenta profissional para testar segurança de APIs REST
Ideal para bug bounty e pentest de APIs
"""

import requests
import json
import argparse
from urllib.parse import urljoin
import time

class APISecurityTester:
    def __init__(self, base_url, api_key=None):
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.results = {
            'target': base_url,
            'tests': [],
            'vulnerabilities': []
        }
    
    def log(self, msg, level='INFO'):
        print(f"[{level}] {msg}")
        if level == 'VULN':
            self.results['vulnerabilities'].append({
                'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
                'description': msg
            })
    
    def test_authentication_bypass(self):
        """Testa bypass de autenticação"""
        self.log("Testing authentication bypass...")
        
        endpoints = ['/api/users', '/api/admin', '/api/v1/users', '/api/profile']
        
        for endpoint in endpoints:
            url = urljoin(self.base_url, endpoint)
            
            # Testa sem autenticação
            try:
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    self.log(f"No authentication required: {endpoint}", 'VULN')
            except:
                pass
            
            # Testa com API key vazia
            try:
                headers = {'Authorization': 'Bearer '}
                response = requests.get(url, headers=headers, timeout=5)
                if response.status_code == 200:
                    self.log(f"Empty token accepted: {endpoint}", 'VULN')
            except:
                pass
    
    def test_idor(self):
        """Testa Insecure Direct Object Reference"""
        self.log("Testing IDOR vulnerabilities...")
        
        # Tenta acessar recursos de outros usuários
        test_ids = ['1', '2', 'admin', '0']
        endpoints = ['/api/users/', '/api/profiles/', '/api/orders/']
        
        for endpoint in endpoints:
            for test_id in test_ids:
                url = urljoin(self.base_url, f"{endpoint}{test_id}")
                try:
                    response = requests.get(url, timeout=5)
                    if response.status_code == 200 and 'error' not in response.text.lower():
                        self.log(f"IDOR possible at: {url}", 'VULN')
                except:
                    pass
    
    def test_rate_limiting(self):
        """Testa rate limiting"""
        self.log("Testing rate limiting...")
        
        url = urljoin(self.base_url, '/api/login')
        
        try:
            start_time = time.time()
            for i in range(10):
                response = requests.post(url, json={'username': 'test', 'password': 'wrong'}, timeout=5)
            
            elapsed = time.time() - start_time
            
            if response.status_code != 429:
                self.log(f"No rate limiting detected (10 requests in {elapsed:.2f}s)", 'VULN')
        except:
            pass
    
    def test_sensitive_data_exposure(self):
        """Testa exposição de dados sensíveis"""
        self.log("Testing for sensitive data exposure...")
        
        url = urljoin(self.base_url, '/api/users')
        
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                
                # Verifica se há dados sensíveis
                sensitive_fields = ['password', 'secret', 'token', 'ssn', 'credit_card']
                
                if isinstance(data, list) and len(data) > 0:
                    sample = data[0]
                    for field in sensitive_fields:
                        if field in str(sample).lower():
                            self.log(f"Sensitive data exposed: {field}", 'VULN')
        except:
            pass
    
    def test_cors_misconfiguration(self):
        """Testa CORS mal configurado"""
        self.log("Testing CORS configuration...")
        
        url = urljoin(self.base_url, '/api/users')
        
        try:
            headers = {'Origin': 'http://evil.com'}
            response = requests.get(url, headers=headers, timeout=5)
            
            acao = response.headers.get('Access-Control-Allow-Origin', '')
            if acao == '*' or 'evil.com' in acao:
                self.log(f"CORS misconfiguration: {acao}", 'VULN')
        except:
            pass
    
    def run_all_tests(self):
        """Executa todos os testes"""
        self.log(f"Starting API security tests on {self.base_url}")
        
        self.test_authentication_bypass()
        self.test_idor()
        self.test_rate_limiting()
        self.test_sensitive_data_exposure()
        self.test_cors_misconfiguration()
        
        self.log(f"\n=== Test Summary ===")
        self.log(f"Vulnerabilities found: {len(self.results['vulnerabilities'])}")
        
        return self.results

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='API Security Testing Toolkit')
    parser.add_argument('url', help='Base URL of the API')
    parser.add_argument('-k', '--api-key', help='API key for authentication')
    parser.add_argument('-o', '--output', help='Output file (JSON)')
    
    args = parser.parse_args()
    
    tester = APISecurityTester(args.url, args.api_key)
    results = tester.run_all_tests()
    
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\nResults saved to {args.output}")
