#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def create_product():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Login no Gumroad
        print("Fazendo login no Gumroad...")
        page.goto("https://app.gumroad.com/login", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        try:
            # Preenche email
            email_input = page.locator("input[type='email'], input[name='email']").first
            if email_input.is_visible(timeout=5000):
                email_input.fill("gilmend97@gmail.com")
                time.sleep(1)
                
                # Preenche senha
                password_input = page.locator("input[type='password']").first
                if password_input.is_visible(timeout=5000):
                    password_input.fill("8#QP%M^4m98@k3Ny")
                    time.sleep(1)
                    
                    # Clica em login
                    login_btn = page.locator("button[type='submit'], button:has-text('Log in'), button:has-text('Sign in')").first
                    if login_btn.is_visible(timeout=5000):
                        login_btn.click()
                        time.sleep(3)
                        
                        page.screenshot(path="/tmp/gumroad_logged_in.png")
                        print("Login realizado")
                        
                        # Vai para página de criar produto
                        print("Navegando para criar produto...")
                        page.goto("https://app.gumroad.com/products/new", wait_until="networkidle", timeout=30000)
                        time.sleep(2)
                        
                        page.screenshot(path="/tmp/gumroad_new_product.png")
                        print("Página de novo produto carregada")
                        
                        # Preenche nome do produto
                        name_input = page.locator("input[name='name'], input[placeholder*='name'], input[placeholder*='Name']").first
                        if name_input.is_visible(timeout=5000):
                            name_input.fill("Cybersecurity Toolkit Pro")
                            time.sleep(1)
                            
                            # Preenche preço
                            price_input = page.locator("input[name='price'], input[placeholder*='price'], input[type='number']").first
                            if price_input.is_visible(timeout=5000):
                                price_input.fill("79.99")
                                time.sleep(1)
                                
                                # Preenche descrição
                                desc_input = page.locator("textarea[name='description'], textarea[placeholder*='description']").first
                                if desc_input.is_visible(timeout=5000):
                                    desc_input.fill("""Professional cybersecurity toolkit with 6 powerful tools:

✓ Web Security Scanner - Detect XSS, SQL injection, and more
✓ API Security Toolkit - Test API vulnerabilities
✓ Recon Tool - Subdomain discovery and enumeration
✓ Port Scanner - Fast and efficient port scanning
✓ Header Analyzer - Analyze HTTP security headers
✓ Password Tool - Password strength analysis

Perfect for security researchers, pentesters, and developers.

Features:
- Python-based tools
- Easy to use CLI interface
- Comprehensive documentation
- Regular updates
- Professional support

License: Personal use license included. Enterprise licenses available.""")
                                    time.sleep(1)
                                    
                                    # Upload do arquivo
                                    file_input = page.locator("input[type='file']").first
                                    if file_input.is_visible(timeout=5000):
                                        file_input.set_input_files("/tmp/cybersecurity_toolkit_complete.zip")
                                        time.sleep(2)
                                        print("Arquivo enviado")
                                        
                                        # Clica em salvar/publicar
                                        save_btn = page.locator("button:has-text('Save'), button:has-text('Publish'), button:has-text('Create')").first
                                        if save_btn.is_visible(timeout=5000):
                                            save_btn.click()
                                            time.sleep(3)
                                            
                                            page.screenshot(path="/tmp/gumroad_product_created.png")
                                            print("Produto criado com sucesso!")
                                            
                                            # Pega URL do produto
                                            url = page.url
                                            print(f"URL do produto: {url}")
        except Exception as e:
            print(f"Erro: {e}")
            page.screenshot(path="/tmp/gumroad_error2.png")
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    create_product()
