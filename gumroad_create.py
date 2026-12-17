#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def create_digital_product():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Login
        print("Fazendo login...")
        page.goto("https://app.gumroad.com/login", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        email_input = page.locator("input[type='email'], input[name='email']").first
        email_input.fill("gilmend97@gmail.com")
        time.sleep(0.5)
        
        password_input = page.locator("input[type='password']").first
        password_input.fill("8#QP%M^4m98@k3Ny")
        time.sleep(0.5)
        
        login_btn = page.locator("button[type='submit']").first
        login_btn.click()
        time.sleep(3)
        
        print("Login realizado, navegando para novo produto...")
        page.goto("https://app.gumroad.com/products/new", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        # Seleciona "Digital product"
        print("Selecionando 'Digital product'...")
        digital_product_btn = page.locator("button:has-text('Digital product')").first
        digital_product_btn.click()
        time.sleep(2)
        
        # Tira screenshot após selecionar
        page.screenshot(path="/tmp/gumroad_after_type_selection.png")
        print("Screenshot após seleção do tipo")
        
        # Preenche nome do produto
        print("Preenchendo nome do produto...")
        name_input = page.locator("input").first
        name_input.fill("Cybersecurity Toolkit Pro")
        time.sleep(0.5)
        
        # Preenche preço
        print("Preenchendo preço...")
        price_input = page.locator("input").nth(1)
        price_input.fill("79.99")
        time.sleep(0.5)
        
        # Clica em "Next: Customize"
        print("Clicando em 'Next: Customize'...")
        next_btn = page.locator("button:has-text('Next: Customize')").first
        next_btn.click()
        time.sleep(3)
        
        # Tira screenshot da página de customização
        page.screenshot(path="/tmp/gumroad_customize.png")
        print("Página de customização carregada")
        
        # Explora a página de customização
        print("\n=== Página de Customização ===")
        
        # Procura textarea para descrição
        textareas = page.locator("textarea").all()
        print(f"Textareas encontrados: {len(textareas)}")
        
        # Procura input de arquivo
        file_inputs = page.locator("input[type='file']").all()
        print(f"Inputs de arquivo encontrados: {len(file_inputs)}")
        
        # Lista botões visíveis
        buttons = page.locator("button:visible").all()
        print(f"Buttons visíveis: {len(buttons)}")
        for i, btn in enumerate(buttons[:15]):
            try:
                btn_text = btn.inner_text() or ""
                print(f"Button {i}: '{btn_text[:50]}'")
            except:
                pass
        
        # Preenche descrição se encontrar textarea
        if len(textareas) > 0:
            print("\nPreenchendo descrição...")
            textareas[0].fill("""Professional cybersecurity toolkit with 6 powerful tools:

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

License: Personal use license included.""")
            time.sleep(1)
        
        # Upload do arquivo se encontrar input de arquivo
        if len(file_inputs) > 0:
            print("\nFazendo upload do arquivo...")
            file_inputs[0].set_input_files("/tmp/cybersecurity_toolkit_complete.zip")
            time.sleep(3)
            print("Arquivo enviado")
        
        # Tira screenshot final
        page.screenshot(path="/tmp/gumroad_final_product.png", full_page=True)
        print("\nScreenshot final salvo")
        
        # Procura botão de publicar
        publish_btn = page.locator("button:has-text('Publish'), button:has-text('Save'), button:has-text('Update')").first
        if publish_btn.is_visible():
            print("\nPublicando produto...")
            publish_btn.click()
            time.sleep(3)
            
            page.screenshot(path="/tmp/gumroad_published.png")
            print("Produto publicado!")
            print(f"URL final: {page.url}")
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    create_digital_product()
