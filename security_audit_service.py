#!/usr/bin/env python3
"""
Automated Security Audit Service
Serviço automatizado de auditoria de segurança
Gera relatórios profissionais completos
"""

import json
import sys
from datetime import datetime
from pathlib import Path
import subprocess

class SecurityAuditService:
    def __init__(self, target_url):
        self.target = target_url
        self.report = {
            'target': target_url,
            'audit_date': datetime.now().isoformat(),
            'auditor': 'Cybersecurity Toolkit Pro - Automated Service',
            'findings': [],
            'risk_level': 'UNKNOWN',
            'recommendations': []
        }
    
    def run_all_scans(self):
        """Executa todos os scans disponíveis"""
        print(f"🔍 Iniciando auditoria de segurança completa em: {self.target}\n")
        
        # 1. Web Security Scan
        print("📡 Executando Web Security Scanner...")
        self._run_scan('web_security_scanner.py', f'{self.target} -o /tmp/web_scan.json')
        
        # 2. API Security Scan
        print("\n🔌 Executando API Security Toolkit...")
        self._run_scan('api_security_toolkit.py', f'{self.target}/api -o /tmp/api_scan.json')
        
        # 3. Reconnaissance
        print("\n🔎 Executando Recon Tool...")
        domain = self.target.replace('https://', '').replace('http://', '').split('/')[0]
        self._run_scan('recon_tool.py', f'{domain} -o /tmp/recon_scan.json')
        
        # 4. Header Analysis
        print("\n📊 Executando Header Analyzer...")
        self._run_scan('header_analyzer.py', f'{self.target} -o /tmp/header_scan.json')
        
        # 5. Port Scan
        print("\n🚪 Executando Port Scanner...")
        self._run_scan('port_scanner.py', f'{domain} -o /tmp/port_scan.json')
        
        # Coleta resultados
        self._collect_results()
        
        # Gera relatório final
        self._generate_final_report()
        
        return self.report
    
    def _run_scan(self, script, args):
        """Executa um scan específico"""
        try:
            cmd = f'python3 {script} {args}'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300)
            if result.returncode == 0:
                print(f"   ✓ {script} concluído com sucesso")
            else:
                print(f"   ⚠ {script} retornou código {result.returncode}")
                if result.stderr:
                    print(f"   Erro: {result.stderr[:200]}")
        except subprocess.TimeoutExpired:
            print(f"   ⏱ {script} excedeu tempo limite")
        except Exception as e:
            print(f"   ✗ Erro ao executar {script}: {e}")
    
    def _collect_results(self):
        """Coleta resultados de todos os scans"""
        scan_files = [
            '/tmp/web_scan.json',
            '/tmp/api_scan.json',
            '/tmp/recon_scan.json',
            '/tmp/header_scan.json',
            '/tmp/port_scan.json'
        ]
        
        for scan_file in scan_files:
            if Path(scan_file).exists():
                try:
                    with open(scan_file, 'r') as f:
                        data = json.load(f)
                        scan_name = Path(scan_file).stem.replace('_scan', '').title()
                        
                        # Extrai vulnerabilidades
                        if 'vulnerabilities' in data:
                            for vuln in data['vulnerabilities']:
                                self.report['findings'].append({
                                    'scan': scan_name,
                                    'severity': vuln.get('severity', 'MEDIUM'),
                                    'description': vuln.get('description', str(vuln)),
                                    'location': vuln.get('location', self.target)
                                })
                        
                        # Extrai informações de segurança
                        if 'security_headers' in data:
                            missing = len([h for h in data['security_headers'].values() if not h.get('present', True)])
                            if missing > 0:
                                self.report['findings'].append({
                                    'scan': 'Headers',
                                    'severity': 'MEDIUM',
                                    'description': f'{missing} headers de segurança ausentes',
                                    'location': self.target
                                })
                        
                        # Extrai portas abertas
                        if 'open_ports' in data:
                            for port in data['open_ports']:
                                self.report['findings'].append({
                                    'scan': 'Ports',
                                    'severity': 'LOW',
                                    'description': f'Porta {port["port"]} ({port["service"]}) aberta',
                                    'location': self.target
                                })
                                
                except Exception as e:
                    print(f"   ⚠ Erro ao ler {scan_file}: {e}")
    
    def _calculate_risk_level(self):
        """Calcula nível de risco baseado nas descobertas"""
        severity_count = {'CRITICAL': 0, 'HIGH': 0, 'MEDIUM': 0, 'LOW': 0}
        
        for finding in self.report['findings']:
            severity = finding.get('severity', 'MEDIUM')
            if severity in severity_count:
                severity_count[severity] += 1
        
        # Calcula score de risco
        risk_score = (
            severity_count['CRITICAL'] * 10 +
            severity_count['HIGH'] * 7 +
            severity_count['MEDIUM'] * 4 +
            severity_count['LOW'] * 1
        )
        
        # Define nível de risco
        if risk_score >= 30:
            self.report['risk_level'] = 'CRITICAL'
        elif risk_score >= 20:
            self.report['risk_level'] = 'HIGH'
        elif risk_score >= 10:
            self.report['risk_level'] = 'MEDIUM'
        else:
            self.report['risk_level'] = 'LOW'
        
        self.report['risk_score'] = risk_score
        self.report['severity_breakdown'] = severity_count
    
    def _generate_recommendations(self):
        """Gera recomendações baseadas nas descobertas"""
        recommendations = []
        
        # Analisa tipos de vulnerabilidades
        vuln_types = set()
        for finding in self.report['findings']:
            desc = finding['description'].lower()
            if 'xss' in desc:
                vuln_types.add('XSS')
            if 'sql' in desc:
                vuln_types.add('SQL_INJECTION')
            if 'header' in desc:
                vuln_types.add('HEADERS')
            if 'port' in desc:
                vuln_types.add('PORTS')
        
        # Gera recomendações específicas
        if 'XSS' in vuln_types:
            recommendations.append({
                'priority': 'HIGH',
                'category': 'XSS Prevention',
                'recommendation': 'Implementar Content Security Policy (CSP) e sanitização de input',
                'details': 'Use bibliotecas como DOMPurify para sanitização e configure headers CSP rigorosos'
            })
        
        if 'SQL_INJECTION' in vuln_types:
            recommendations.append({
                'priority': 'CRITICAL',
                'category': 'SQL Injection Prevention',
                'recommendation': 'Usar prepared statements e parameterized queries',
                'details': 'Nunca concatene input do usuário diretamente em queries SQL'
            })
        
        if 'HEADERS' in vuln_types:
            recommendations.append({
                'priority': 'MEDIUM',
                'category': 'Security Headers',
                'recommendation': 'Implementar headers de segurança recomendados',
                'details': 'Adicione HSTS, X-Frame-Options, X-Content-Type-Options, CSP'
            })
        
        if 'PORTS' in vuln_types:
            recommendations.append({
                'priority': 'LOW',
                'category': 'Port Security',
                'recommendation': 'Revisar e fechar portas desnecessárias',
                'details': 'Mantenha apenas portas essenciais abertas e use firewall para restringir acesso'
            })
        
        # Recomendações gerais
        recommendations.append({
            'priority': 'MEDIUM',
            'category': 'General Security',
            'recommendation': 'Implementar programa regular de testes de segurança',
            'details': 'Realize auditorias trimestrais e testes de penetração anuais'
        })
        
        self.report['recommendations'] = recommendations
    
    def _generate_final_report(self):
        """Gera relatório final completo"""
        self._calculate_risk_level()
        self._generate_recommendations()
        
        # Adiciona resumo executivo
        self.report['executive_summary'] = {
            'total_findings': len(self.report['findings']),
            'risk_level': self.report['risk_level'],
            'critical_issues': self.report['severity_breakdown']['CRITICAL'],
            'high_issues': self.report['severity_breakdown']['HIGH'],
            'medium_issues': self.report['severity_breakdown']['MEDIUM'],
            'low_issues': self.report['severity_breakdown']['LOW']
        }
        
        # Salva relatório
        output_file = f'/tmp/security_audit_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        with open(output_file, 'w') as f:
            json.dump(self.report, f, indent=2)
        
        print(f"\n✅ Auditoria concluída!")
        print(f"📄 Relatório salvo em: {output_file}")
        print(f"⚠️  Nível de risco: {self.report['risk_level']}")
        print(f"🔍 Total de descobertas: {len(self.report['findings'])}")
        
        return output_file

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Uso: python3 security_audit_service.py <url_alvo>")
        print("Exemplo: python3 security_audit_service.py https://exemplo.com")
        sys.exit(1)
    
    target = sys.argv[1]
    service = SecurityAuditService(target)
    report_file = service.run_all_scans()
    
    print(f"\n💼 Relatório profissional gerado com sucesso!")
    print(f"📧 Envie este relatório para clientes como serviço de auditoria")
