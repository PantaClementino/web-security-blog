# Guia Completo de Segurança Web
## Identificando e Explorando Vulnerabilidades Comuns

### Introdução

Este guia prático ensina como identificar vulnerabilidades comuns em aplicações web usando ferramentas profissionais. Ideal para bug bounty hunters, pentesters e desenvolvedores que querem melhorar a segurança de suas aplicações.

**Aviso Legal**: Use estas técnicas APENAS em sistemas que você tem permissão explícita para testar.

---

## Capítulo 1: XSS (Cross-Site Scripting)

### O que é XSS?

XSS é uma vulnerabilidade que permite injetar scripts maliciosos em páginas web visualizadas por outros usuários.

### Tipos de XSS

1. **XSS Refletido**: O script é refletido imediatamente na resposta
2. **XSS Armazenado**: O script é armazenado no servidor e executado quando outros usuários acessam a página
3. **XSS DOM-based**: O script é executado no DOM da página

### Como Identificar

```python
# Exemplo de teste básico
payloads = [
    "<script>alert('XSS')</script>",
    "'\"><script>alert('XSS')</script>",
    "<img src=x onerror=alert('XSS')>"
]

for payload in payloads:
    response = requests.get(f"{url}{payload}")
    if payload in response.text:
        print(f"XSS encontrado em: {url}")
```

### Como Prevenir

- Sanitizar todas as entradas do usuário
- Usar Content Security Policy (CSP)
- Escapar output no HTML
- Usar bibliotecas como DOMPurify

---

## Capítulo 2: SQL Injection

### O que é SQL Injection?

SQL Injection permite executar queries SQL maliciosas através de entradas do usuário.

### Como Identificar

```python
payloads = ["'", "' OR '1'='1", "admin'--", "1' OR '1'='1"]

for payload in payloads:
    response = requests.get(f"{url}{payload}")
    sql_errors = ["SQL syntax", "mysql_fetch", "Unclosed quotation mark"]
    
    for error in sql_errors:
        if error in response.text:
            print(f"SQL Injection possível em: {url}")
```

### Como Prevenir

- Usar prepared statements
- Parameterized queries
- Validação rigorosa de entrada
- Usar ORM (Object-Relational Mapping)

---

## Capítulo 3: IDOR (Insecure Direct Object Reference)

### O que é IDOR?

IDOR ocorre quando uma aplicação expõe referências diretas a objetos internos, permitindo acesso não autorizado.

### Como Identificar

```python
# Testar diferentes IDs de usuário
test_ids = ['1', '2', 'admin', '0']
endpoints = ['/api/users/', '/api/profiles/']

for endpoint in endpoints:
    for test_id in test_ids:
        url = f"{base_url}{endpoint}{test_id}"
        response = requests.get(url)
        if response.status_code == 200:
            print(f"IDOR possível: {url}")
```

### Como Prevenir

- Implementar controle de acesso adequado
- Usar IDs aleatórios em vez de sequenciais
- Validar permissões em cada requisição

---

## Capítulo 4: Segurança de APIs

### Autenticação e Autorização

```python
# Testar bypass de autenticação
endpoints = ['/api/users', '/api/admin']

for endpoint in endpoints:
    # Sem autenticação
    response = requests.get(f"{base_url}{endpoint}")
    if response.status_code == 200:
        print(f"Sem autenticação: {endpoint}")
    
    # Com token vazio
    headers = {'Authorization': 'Bearer '}
    response = requests.get(f"{base_url}{endpoint}", headers=headers)
    if response.status_code == 200:
        print(f"Token vazio aceito: {endpoint}")
```

### CORS Misconfiguration

```python
headers = {'Origin': 'http://evil.com'}
response = requests.get(url, headers=headers)

acao = response.headers.get('Access-Control-Allow-Origin', '')
if acao == '*' or 'evil.com' in acao:
    print(f"CORS mal configurado: {acao}")
```

---

## Capítulo 5: Headers de Segurança

### Headers Importantes

1. **Strict-Transport-Security (HSTS)**
   - Força uso de HTTPS
   - Previne ataques Man-in-the-Middle

2. **Content-Security-Policy (CSP)**
   - Controla recursos que podem ser carregados
   - Previne XSS

3. **X-Frame-Options**
   - Previne clickjacking
   - Valores: DENY, SAMEORIGIN

4. **X-Content-Type-Options**
   - Previne MIME sniffing
   - Valor: nosniff

### Como Verificar

```python
security_headers = {
    'Strict-Transport-Security': 'HSTS',
    'Content-Security-Policy': 'CSP',
    'X-Frame-Options': 'Clickjacking protection',
    'X-Content-Type-Options': 'MIME sniffing protection'
}

for header, description in security_headers.items():
    if header not in response.headers:
        print(f"Faltando: {description}")
```

---

## Capítulo 6: Reconhecimento

### Descoberta de Subdomínios

```python
subdomains = ['www', 'mail', 'api', 'dev', 'staging', 'admin']

for sub in subdomains:
    full_domain = f"{sub}.{domain}"
    try:
        ip = socket.gethostbyname(full_domain)
        print(f"Encontrado: {full_domain} -> {ip}")
    except socket.gaierror:
        pass
```

### Detecção de Tecnologias

```python
# Detectar por headers
server = response.headers.get('Server', '')
powered_by = response.headers.get('X-Powered-By', '')

# Detectar por cookies
cookies = response.headers.get('Set-Cookie', '')
if 'PHPSESSID' in cookies:
    print("PHP detectado")
```

---

## Capítulo 7: Ferramentas Profissionais

### Web Security Scanner

Automatiza testes de XSS, SQL Injection e outras vulnerabilidades web.

**Uso**:
```bash
python3 web_security_scanner.py https://target.com -o report.json
```

### API Security Toolkit

Testa autenticação, autorização e configurações de API.

**Uso**:
```bash
python3 api_security_toolkit.py https://api.target.com -o report.json
```

### Recon Tool

Descobre subdomínios, tecnologias e endpoints.

**Uso**:
```bash
python3 recon_tool.py target.com -o recon.json
```

---

## Capítulo 8: Boas Práticas

### Para Desenvolvedores

1. **Validação de Entrada**
   - Nunca confie em dados do usuário
   - Valide tipo, tamanho e formato

2. **Autenticação Segura**
   - Use hashing forte (bcrypt, Argon2)
   - Implemente 2FA quando possível

3. **Controle de Acesso**
   - Princípio do menor privilégio
   - Valide permissões em cada requisição

4. **Criptografia**
   - Use HTTPS em toda a aplicação
   - Criptogue dados sensíveis em repouso

### Para Pentesters

1. **Escopo Definido**
   - Sempre tenha permissão por escrito
   - Respeite os limites do escopo

2. **Documentação**
   - Documente todos os testes realizados
   - Inclua evidências (screenshots, logs)

3. **Reporte Responsável**
   - Reporte vulnerabilidades imediatamente
   - Não explore além do necessário

---

## Capítulo 9: Recursos Adicionais

### Ferramentas Recomendadas

- **Burp Suite**: Proxy de interceptação
- **OWASP ZAP**: Scanner de vulnerabilidades
- **Nmap**: Scanner de portas
- **SQLMap**: Detecção de SQL Injection

### Comunidades

- **OWASP**: Open Web Application Security Project
- **HackerOne**: Plataforma de bug bounty
- **Bugcrowd**: Plataforma de bug bounty
- **Reddit**: r/netsec, r/bugbounty

### Certificações

- **OSCP**: Offensive Security Certified Professional
- **CEH**: Certified Ethical Hacker
- **CISSP**: Certified Information Systems Security Professional

---

## Conclusão

Segurança web é um campo em constante evolução. Mantenha-se atualizado, pratique em ambientes controlados e sempre teste com responsabilidade.

**Lembre-se**: O objetivo é melhorar a segurança, não causar danos.

---

## Sobre o Autor

Este guia foi criado como parte do **Cybersecurity Toolkit Pro**, um conjunto completo de ferramentas profissionais para testes de segurança.

**Contato**: vendas@cybertoolkit.pro

**Website**: https://cybertoolkit.pro

---

© 2024 Cybersecurity Toolkit Pro. Todos os direitos reservados.
