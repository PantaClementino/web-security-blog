#!/usr/bin/env python3
"""
Network Port Scanner
Scanner de portas rápido e eficiente para testes de segurança
"""

import socket
import concurrent.futures
import argparse
import json
import time
from datetime import datetime

class PortScanner:
    def __init__(self, target, ports=None, timeout=1):
        self.target = target
        self.timeout = timeout
        self.ports = ports or self.get_common_ports()
        self.results = {
            'target': target,
            'timestamp': datetime.now().isoformat(),
            'open_ports': [],
            'closed_ports': [],
            'filtered_ports': []
        }
    
    def get_common_ports(self):
        """Retorna lista de portas comuns"""
        return [
            20, 21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 993, 995,
            1433, 1521, 3306, 3389, 5432, 5900, 8080, 8443, 8888
        ]
    
    def get_service_name(self, port):
        """Retorna nome do serviço baseado na porta"""
        services = {
            20: 'FTP-Data', 21: 'FTP', 22: 'SSH', 23: 'Telnet',
            25: 'SMTP', 53: 'DNS', 80: 'HTTP', 110: 'POP3',
            143: 'IMAP', 443: 'HTTPS', 445: 'SMB', 993: 'IMAPS',
            995: 'POP3S', 1433: 'MSSQL', 1521: 'Oracle', 3306: 'MySQL',
            3389: 'RDP', 5432: 'PostgreSQL', 5900: 'VNC',
            8080: 'HTTP-Alt', 8443: 'HTTPS-Alt', 8888: 'HTTP-Proxy'
        }
        return services.get(port, 'Unknown')
    
    def scan_port(self, port):
        """Escaneia uma porta específica"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((self.target, port))
            sock.close()
            
            if result == 0:
                service = self.get_service_name(port)
                return {
                    'port': port,
                    'status': 'open',
                    'service': service
                }
            else:
                return {
                    'port': port,
                    'status': 'closed',
                    'service': self.get_service_name(port)
                }
        except socket.timeout:
            return {
                'port': port,
                'status': 'filtered',
                'service': self.get_service_name(port)
            }
        except Exception as e:
            return {
                'port': port,
                'status': 'error',
                'service': self.get_service_name(port),
                'error': str(e)
            }
    
    def scan(self, threads=100):
        """Executa scan completo com múltiplas threads"""
        print(f"\n=== Iniciando scan em {self.target} ===\n")
        print(f"Escaneando {len(self.ports)} portas com {threads} threads...\n")
        
        start_time = time.time()
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:
            futures = {executor.submit(self.scan_port, port): port for port in self.ports}
            
            for future in concurrent.futures.as_completed(futures):
                result = future.result()
                
                if result['status'] == 'open':
                    self.results['open_ports'].append(result)
                    print(f"✓ Porta {result['port']:5d} ({result['service']:15s}) - ABERTA")
                elif result['status'] == 'closed':
                    self.results['closed_ports'].append(result)
                elif result['status'] == 'filtered':
                    self.results['filtered_ports'].append(result)
                    print(f"✗ Porta {result['port']:5d} ({result['service']:15s}) - FILTRADA")
        
        elapsed = time.time() - start_time
        
        print(f"\n=== Scan concluído em {elapsed:.2f} segundos ===")
        print(f"Portas abertas: {len(self.results['open_ports'])}")
        print(f"Portas filtradas: {len(self.results['filtered_ports'])}")
        print(f"Portas fechadas: {len(self.results['closed_ports'])}")
        
        return self.results
    
    def save_results(self, filename):
        """Salva resultados em arquivo JSON"""
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"\nResultados salvos em: {filename}")

def main():
    parser = argparse.ArgumentParser(description='Network Port Scanner')
    parser.add_argument('target', help='Target host (IP or domain)')
    parser.add_argument('-p', '--ports', help='Ports to scan (e.g., 80,443,8080 or 1-1000)')
    parser.add_argument('-t', '--timeout', type=float, default=1.0, help='Timeout in seconds (default: 1.0)')
    parser.add_argument('-T', '--threads', type=int, default=100, help='Number of threads (default: 100)')
    parser.add_argument('-o', '--output', help='Output file (JSON)')
    
    args = parser.parse_args()
    
    # Parse ports
    if args.ports:
        if '-' in args.ports:
            start, end = map(int, args.ports.split('-'))
            ports = list(range(start, end + 1))
        else:
            ports = [int(p) for p in args.ports.split(',')]
    else:
        ports = None
    
    scanner = PortScanner(args.target, ports, args.timeout)
    results = scanner.scan(args.threads)
    
    if args.output:
        scanner.save_results(args.output)

if __name__ == '__main__':
    main()
