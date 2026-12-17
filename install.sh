#!/bin/bash
# Security Testing Toolkit Pro - Instalador
# Instala todas as ferramentas e dependências

echo "=== Security Testing Toolkit Pro - Instalador ==="
echo ""

# Verifica Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Por favor, instale Python 3.7+"
    exit 1
fi

echo "✅ Python 3 encontrado"

# Instala dependências
echo "📦 Instalando dependências..."
pip3 install -q requests dnspython

echo "✅ Dependências instaladas"

# Cria links simbólicos
echo "🔧 Configurando comandos..."

chmod +x web_security_scanner.py
chmod +x api_security_toolkit.py
chmod +x recon_tool.py

# Cria diretório de relatórios
mkdir -p reports

echo "✅ Configuração completa"

echo ""
echo "=== Instalação concluída com sucesso! ==="
echo ""
echo "Comandos disponíveis:"
echo "  python3 web_security_scanner.py <url> [-o report.json]"
echo "  python3 api_security_toolkit.py <url> [-k api_key] [-o report.json]"
echo "  python3 recon_tool.py <domain> [-o ./reports]"
echo ""
echo "Exemplo:"
echo "  python3 web_security_scanner.py https://example.com -o reports/scan.json"
echo ""
