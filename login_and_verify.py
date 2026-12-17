#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def login_gumroad_and_verify():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Login no Gumroad
        print("=== Fazendo login no Gumroad ===")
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
        
        print(f"URL após login: {page.url}")
        page.screenshot(path="/tmp/gumroad_logged_in_check.png")
        
        # Verifica produtos
        print("\n=== Verificando produtos ===")
        page.goto("https://app.gumroad.com/products", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        page.screenshot(path="/tmp/gumroad_products_list.png")
        
        # Lista produtos
        products = page.locator("[class*='product'], a[href*='/l/']").all()
        print(f"Produtos encontrados: {len(products)}")
        
        for prod in products[:5]:
            try:
                text = prod.inner_text()
                if text and len(text) < 200:
                    print(f"  - {text[:100]}")
            except:
                pass
        
        # Verifica configurações de pagamento
        print("\n=== Verificando configurações de pagamento ===")
        page.goto("https://app.gumroad.com/settings/payments", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        page.screenshot(path="/tmp/gumroad_payments_settings.png")
        
        # Verifica se Stripe está configurado
        stripe_section = page.locator("text=/stripe/i").first
        if stripe_section.is_visible():
            print("Stripe mencionado na página")
        
        # Verifica alertas
        alerts = page.locator("[class*='alert'], [class*='warning'], [class*='notice']").all()
        for alert in alerts:
            try:
                text = alert.inner_text()
                if text:
                    print(f"Alerta: {text[:150]}")
            except:
                pass
        
        print("\n=== Tentando publicar no Reddit ===")
        page.goto("https://www.reddit.com/", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        # Verifica se está logado
        login_btn = page.locator("button:has-text('Log In'), a:has-text('Log In')").first
        if login_btn.is_visible():
            print("Reddit não está logado, tentando login...")
            login_btn.click()
            time.sleep(2)
            
            # Preenche email/username
            username_input = page.locator("input[name='username'], input[placeholder*='username']").first
            if username_input.is_visible():
                username_input.fill("cybersecpro")
                time.sleep(0.5)
                
                password_input = page.locator("input[type='password']").first
                if password_input.is_visible():
                    password_input.fill("8#QP%M^4m98@k3Ny")
                    time.sleep(0.5)
                    
                    submit_btn = page.locator("button[type='submit']").first
                    if submit_btn.is_visible():
                        submit_btn.click()
                        time.sleep(3)
                        
                        page.screenshot(path="/tmp/reddit_logged_in.png")
                        print("Login no Reddit realizado!")
        else:
            print("Reddit já está logado ou botão não encontrado")
        
        time.sleep(5)
        browser.close()

if __name__ == "__main__":
    login_gumroad_and_verify()
