#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def verify_and_expand():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Verifica o produto no Gumroad
        print("Verificando produto no Gumroad...")
        page.goto("https://gumroad.com/l/xlrfit", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        page.screenshot(path="/tmp/gumroad_public_page.png")
        print(f"URL pública: {page.url}")
        
        # Pega informações da página
        title = page.title()
        print(f"Título: {title}")
        
        # Procura preço
        price_elements = page.locator("text=/\\$|€|\\d+\\.\\d{2}/").all()
        if price_elements:
            print(f"Preço encontrado na página")
        
        # Agora cria conta no Payhip (alternativa ao Gumroad)
        print("\n\n=== Criando conta no Payhip ===")
        page.goto("https://payhip.com/signup", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        # Preenche formulário de signup
        try:
            # Email
            email_input = page.locator("input[type='email'], input[name='email']").first
            if email_input.is_visible():
                email_input.fill("gilmend97@gmail.com")
                time.sleep(0.5)
                
                # Senha
                password_input = page.locator("input[type='password']").first
                if password_input.is_visible():
                    password_input.fill("8#QP%M^4m98@k3Ny")
                    time.sleep(0.5)
                    
                    # Nome da loja
                    store_input = page.locator("input[name='store_name'], input[placeholder*='store']").first
                    if store_input.is_visible():
                        store_input.fill("CyberSecPro")
                        time.sleep(0.5)
                    
                    # Submit
                    signup_btn = page.locator("button[type='submit'], button:has-text('Sign up'), button:has-text('Create')").first
                    if signup_btn.is_visible():
                        signup_btn.click()
                        time.sleep(3)
                        
                        page.screenshot(path="/tmp/payhip_signup.png")
                        print("Conta Payhip criada!")
                        
                        # Cria produto
                        print("Criando produto no Payhip...")
                        page.goto("https://payhip.com/client/products/create", wait_until="networkidle", timeout=30000)
                        time.sleep(2)
                        
                        # Seleciona tipo digital
                        digital_btn = page.locator("button:has-text('Digital'), a:has-text('Digital')").first
                        if digital_btn.is_visible():
                            digital_btn.click()
                            time.sleep(2)
                            
                            # Preenche nome
                            name_input = page.locator("input[name='name'], input[placeholder*='name']").first
                            if name_input.is_visible():
                                name_input.fill("Cybersecurity Toolkit Pro")
                                time.sleep(0.5)
                                
                                # Preenche preço
                                price_input = page.locator("input[name='price'], input[type='number']").first
                                if price_input.is_visible():
                                    price_input.fill("79.99")
                                    time.sleep(0.5)
                                    
                                    # Upload
                                    file_input = page.locator("input[type='file']").first
                                    if file_input.is_visible():
                                        file_input.set_input_files("/tmp/cybersecurity_toolkit_complete.zip")
                                        time.sleep(3)
                                        print("Arquivo enviado para Payhip")
                                        
                                        # Publica
                                        publish_btn = page.locator("button:has-text('Publish'), button:has-text('Save')").first
                                        if publish_btn.is_visible():
                                            publish_btn.click()
                                            time.sleep(3)
                                            
                                            page.screenshot(path="/tmp/payhip_product.png")
                                            print("Produto publicado no Payhip!")
                                            print(f"URL: {page.url}")
        except Exception as e:
            print(f"Erro no Payhip: {e}")
            page.screenshot(path="/tmp/payhip_error.png")
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    verify_and_expand()
