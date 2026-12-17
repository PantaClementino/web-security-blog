#!/usr/bin/env python3
"""
HTTP Security Headers Analyzer
Analisa headers de segurança de aplicações web
"""

import requests
import argparse
import json
from datetime import datetime
from urllib.parse import urlparse

class HeaderAnalyzer:
    def __init__(self, url):
        self.url = url
        self.domain = urlparse(url).netloc
        self.results = {
            'url': url,
            'domain': self.domain,
            'timestamp': datetime.now().isoformat(),
            'headers': {},
            'security_headers': {},
            'missing_headers': [],
            'recommendations': [],
            'grade': 'F'
        }
    
    def analyze(self):
        """Analisa todos os headers"""
        print(f"\n=== Analisando headers de {self.url} ===\n")
        
        try:
            response = requests.get(self.url, timeout=10, allow_redirects=True)
            self.results['headers'] = dict(response.headers)
            self.results['status_code'] = response.status_code
            
            # Analisa headers de segurança
            self.check_security_headers()
            
            # Calcula nota
            self.calculate_grade()
            
            # Gera recomendações
            self.generate_recommendations()
            
            return self.results
            
        except requests.exceptions.RequestException as e:
            print(f"Erro ao acessar {self.url}: {e}")
            return None
    
    def check_security_headers(self):
        """Verifica headers de segurança importantes"""
        
        security_checks = {
            'Strict-Transport-Security': {
                'name': 'HSTS',
                'description': 'HTTP Strict Transport Security',
                'importance': 'HIGH',
                'check': self.check_hsts
            },
            'Content-Security-Policy': {
                'name': 'CSP',
                'description': 'Content Security Policy',
                'importance': 'HIGH',
                'check': self.check_csp
            },
            'X-Frame-Options': {
                'name': 'X-Frame-Options',
                'description': 'Clickjacking Protection',
                'importance': 'MEDIUM',
                'check': self.check_xframe
            },
            'X-Content-Type-Options': {
                'name': 'X-Content-Type-Options',
                'description': 'MIME Sniffing Protection',
                'importance': 'MEDIUM',
                'check': self.check_xcontent
            },
            'X-XSS-Protection': {
                'name': 'X-XSS-Protection',
                'description': 'XSS Protection',
                'importance': 'LOW',
                'check': self.check_xxss
            },
            'Referrer-Policy': {
                'name': 'Referrer-Policy',
                'description': 'Referrer Policy',
                'importance': 'MEDIUM',
                'check': self.check_referrer
            },
            'Permissions-Policy': {
                'name': 'Permissions-Policy',
                'description': 'Permissions Policy',
                'importance': 'LOW',
                'check': self.check_permissions
            }
        }
        
        score = 0
        max_score = 0
        
        for header, info in security_checks.items():
            max_score += 1
            
            if header in self.results['headers']:
                value = self.results['headers'][header]
                check_result = info['check'](value)
                
                self.results['security_headers'][header] = {
                    'name': info['name'],
                    'value': value,
                    'status': 'PRESENT',
                    'importance': info['importance'],
                    'valid': check_result['valid'],
                    'details': check_result['details']
                }
                
                if check_result['valid']:
                    score += 1
                    print(f"✓ {info['name']}: {value}")
                else:
                    print(f"⚠ {info['name']}: {value} (configuração incorreta)")
            else:
                self.results['missing_headers'].append({
                    'header': header,
                    'name': info['name'],
                    'description': info['description'],
                    'importance': info['importance']
                })
                print(f"✗ {info['name']}: AUSENTE")
        
        self.results['score'] = score
        self.results['max_score'] = max_score
    
    def check_hsts(self, value):
        """Verifica configuração HSTS"""
        valid = 'max-age=' in value
        details = []
        
        if 'includeSubDomains' in value:
            details.append('Inclui subdomínios')
        if 'preload' in value:
            details.append('Suporta preload')
        
        return {'valid': valid, 'details': ', '.join(details) if details else 'Configuração básica'}
    
    def check_csp(self, value):
        """Verifica configuração CSP"""
        valid = len(value) > 0
        details = []
        
        if "'self'" in value:
            details.append('Permite recursos próprios')
        if "'unsafe-inline'" in value:
            details.append('⚠ Permite inline (menos seguro)')
        if "'unsafe-eval'" in value:
            details.append('⚠ Permite eval (menos seguro)')
        
        return {'valid': valid, 'details': ', '.join(details) if details else 'Política definida'}
    
    def check_xframe(self, value):
        """Verifica X-Frame-Options"""
        valid = value.upper() in ['DENY', 'SAMEORIGIN']
        details = f'Modo: {value}'
        return {'valid': valid, 'details': details}
    
    def check_xcontent(self, value):
        """Verifica X-Content-Type-Options"""
        valid = value.lower() == 'nosniff'
        return {'valid': valid, 'details': value}
    
    def check_xxss(self, value):
        """Verifica X-XSS-Protection"""
        valid = '1' in value
        details = value
        return {'valid': valid, 'details': details}
    
    def check_referrer(self, value):
        """Verifica Referrer-Policy"""
        valid = len(value) > 0
        return {'valid': valid, 'details': value}
    
    def check_permissions(self, value):
        """Verifica Permissions-Policy"""
        valid = len(value) > 0
        return {'valid': valid, 'details': value}
    
    def calculate_grade(self):
        """Calcula nota de segurança"""
        if self.results['max_score'] == 0:
            self.results['grade'] = 'F'
            return
        
        percentage = (self.results['score'] / self.results['max_score']) * 100
        
        if percentage >= 90:
            grade = 'A+'
        elif percentage >= 80:
            grade = 'A'
        elif percentage >= 70:
            grade = 'B'
        elif percentage >= 60:
            grade = 'C'
        elif percentage >= 50:
            grade = 'D'
        else:
            grade = 'F'
        
        self.results['grade'] = grade
        self.results['percentage'] = percentage
    
    def generate_recommendations(self):
        """Gera recomendações de melhoria"""
        recommendations = []
        
        for missing in self.results['missing_headers']:
            importance = missing['importance']
            header = missing['header']
            name = missing['name']
            
            if importance == 'HIGH':
                priority = 'ALTA'
            elif importance == 'MEDIUM':
                priority = 'MÉDIA'
            else:
                priority = 'BAIXA'
            
            recommendations.append({
                'priority': priority,
                'header': header,
                'name': name,
                'recommendation': f'Adicionar header {header}',
                'example': self.get_example(header)
            })
        
        # Ordena por prioridade
        priority_order = {'ALTA': 0, 'MÉDIA': 1, 'BAIXA': 2}
        recommendations.sort(key=lambda x: priority_order[x['priority']])
        
        self.results['recommendations'] = recommendations
    
    def get_example(self, header):
        """Retorna exemplo de configuração"""
        examples = {
            'Strict-Transport-Security': 'max-age=31536000; includeSubDomains; preload',
            'Content-Security-Policy': "default-src 'self'; script-src 'self' 'unsafe-inline'",
            'X-Frame-Options': 'DENY',
            'X-Content-Type-Options': 'nosniff',
            'X-XSS-Protection': '1; mode=block',
            'Referrer-Policy': 'strict-origin-when-cross-origin',
            'Permissions-Policy': 'geolocation=(), microphone=()'
        }
        return examples.get(header, '')
    
    def print_summary(self):
        """Imprime resumo da análise"""
        print(f"\n=== Resumo da Análise ===\n")
        print(f"Nota: {self.results['grade']}")
        print(f"Score: {self.results['score']}/{self.results['max_score']}")
        print(f"Headers de segurança presentes: {len(self.results['security_headers'])}")
        print(f"Headers faltando: {len(self.results['missing_headers'])}")
        
        if self.results['recommendations']:
            print(f"\n=== Recomendações ===\n")
            for i, rec in enumerate(self.results['recommendations'], 1):
                print(f"{i}. [{rec['priority']}] {rec['recommendation']}")
                print(f"   Exemplo: {rec['example']}\n")
    
    def save_results(self, filename):
        """Salva resultados em JSON"""
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"\nResultados salvos em: {filename}")

def main():
    parser = argparse.ArgumentParser(description='HTTP Security Headers Analyzer')
    parser.add_argument('url', help='URL to analyze')
    parser.add_argument('-o', '--output', help='Output file (JSON)')
    
    args = parser.parse_args()
    
    analyzer = HeaderAnalyzer(args.url)
    results = analyzer.analyze()
    
    if results:
        analyzer.print_summary()
        
        if args.output:
            analyzer.save_results(args.output)

if __name__ == '__main__':
    main()
