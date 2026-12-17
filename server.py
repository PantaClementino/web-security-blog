#!/usr/bin/env python3
"""
Simple Web Server for Sales Page
Servidor web simples para hospedar a página de vendas
"""

import http.server
import socketserver
import os
import sys
from pathlib import Path

PORT = 8080
DIRECTORY = Path(__file__).parent

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)
    
    def do_GET(self):
        if self.path == '/' or self.path == '/index.html':
            self.path = '/sales_page.html'
        return super().do_GET()

if __name__ == '__main__':
    print(f"🚀 Servidor iniciando na porta {PORT}")
    print(f"📁 Servindo arquivos de: {DIRECTORY}")
    print(f"🌐 Acesse: http://localhost:{PORT}")
    print(f"⏹️  Pressione Ctrl+C para parar\n")
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n✅ Servidor parado")
            sys.exit(0)
