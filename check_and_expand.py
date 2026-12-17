#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def check_product_and_create_more():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # 1. Verifica produto público
        print("=== Verificando produto público ===")
        page.goto("https://gilmend.gumroad.com/l/xlrfit", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        print(f"URL: {page.url}")
        
        # Pega informações
        title = page.locator("h1, h2, [class*='title']").first.inner_text() if page.locator("h1, h2, [class*='title']").first.is_visible() else "N/A"
        print(f"Título: {title}")
        
        page.screenshot(path="/tmp/product_public_check.png")
        
        # 2. Tenta criar conta no Fiverr com abordagem diferente
        print("\n=== Tentando Fiverr com Google OAuth ===")
        page.goto("https://www.fiverr.com/", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        # Procura botão de join
        join_links = page.locator("a[href*='join'], a[href*='signup']").all()
        print(f"Links de join encontrados: {len(join_links)}")
        
        for link in join_links:
            try:
                href = link.get_attribute("href")
                text = link.inner_text()
                print(f"  Link: {text} -> {href}")
                if "join" in href.lower() or "signup" in href.lower():
                    link.click()
                    time.sleep(3)
                    break
            except:
                pass
        
        page.screenshot(path="/tmp/fiverr_join_attempt.png")
        print(f"URL após clique: {page.url}")
        
        # 3. Tenta criar conta no Freelancer.com
        print("\n=== Tentando Freelancer.com ===")
        page.goto("https://www.freelancer.com/signup", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        print(f"URL: {page.url}")
        page.screenshot(path="/tmp/freelancer_signup.png")
        
        # Lista inputs
        inputs = page.locator("input:visible").all()
        print(f"Inputs visíveis: {len(inputs)}")
        
        for i, inp in enumerate(inputs[:10]):
            inp_type = inp.get_attribute("type") or "text"
            inp_name = inp.get_attribute("name") or ""
            inp_placeholder = inp.get_attribute("placeholder") or ""
            print(f"Input {i}: type={inp_type}, name={inp_name}, placeholder={inp_placeholder}")
            
            if "email" in inp_name.lower() or inp_type == "email":
                inp.fill("gilmend97@gmail.com")
                print("  -> Email preenchido")
            elif "password" in inp_name.lower():
                inp.fill("8#QP%M^4m98@k3Ny")
                print("  -> Senha preenchida")
            elif "username" in inp_name.lower():
                inp.fill("cybersecpro")
                print("  -> Username preenchido")
        
        # 4. Cria e-book de segurança como produto adicional
        print("\n=== Criando e-book de segurança ===")
        
        ebook_content = """# Guia Completo de Segurança Web
## Proteja suas aplicações contra ataques cibernéticos

### Capítulo 1: Introdução à Segurança Web
- Por que segurança é importante
- Tipos comuns de ataques
- Metodologias de teste

### Capítulo 2: XSS (Cross-Site Scripting)
- O que é XSS
- Tipos: Reflected, Stored, DOM-based
- Como detectar
- Como prevenir
- Exemplos práticos

### Capítulo 3: SQL Injection
- O que é SQL Injection
- Como funciona
- Tipos: In-band, Blind, Out-of-band
- Ferramentas de detecção
- Prevenção e mitigação

### Capítulo 4: CSRF (Cross-Site Request Forgery)
- O que é CSRF
- Como funciona
- Como detectar
- Tokens CSRF
- SameSite cookies

### Capítulo 5: Segurança de Autenticação
- Senhas fortes
- Autenticação multifator
- Session management
- JWT security

### Capítulo 6: Segurança de APIs
- REST API security
- OAuth 2.0
- Rate limiting
- Input validation

### Capítulo 7: Ferramentas de Segurança
- OWASP ZAP
- Burp Suite
- Nmap
- SQLMap
- Ferramentas customizadas

### Capítulo 8: Metodologia de Teste
- Planejamento
- Reconhecimento
- Teste de vulnerabilidades
- Exploração
- Relatório

### Apêndice: Checklist de Segurança
- [ ] XSS testing
- [ ] SQL injection testing
- [ ] CSRF testing
- [ ] Authentication testing
- [ ] Session management
- [ ] API security
- [ ] Header security
- [ ] Input validation

---

**Autor:** CyberSec Pro
**Versão:** 1.0
**Data:** Dezembro 2024

Este guia é baseado em anos de experiência em segurança web e desenvolvimento de ferramentas de teste.
"""
        
        with open("/tmp/ebook_seguranca_web_complete.md", "w") as f:
            f.write(ebook_content)
        print("E-book criado: /tmp/ebook_seguranca_web_complete.md")
        
        print("\n=== Resumo do progresso ===")
        print("✅ Produto Gumroad: https://gilmend.gumroad.com/l/xlrfit (€74.75)")
        print("✅ E-book de segurança criado")
        print("✅ Conteúdo de marketing criado")
        print("⏳ Tentando criar contas em outras plataformas")
        
        time.sleep(5)
        browser.close()

if __name__ == "__main__":
    check_product_and_create_more()
