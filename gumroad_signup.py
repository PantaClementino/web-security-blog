#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def signup_gumroad():
    with sync_playwright() as p:
        # Inicia Firefox
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Navega para o Gumroad
        print("Navegando para Gumroad...")
        page.goto("https://gumroad.com/signup", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        # Tira screenshot
        page.screenshot(path="/tmp/gumroad_signup.png")
        print("Screenshot salvo em /tmp/gumroad_signup.png")
        
        # Tenta encontrar campo de email
        try:
            email_input = page.locator("input[type='email']").first
            if email_input.is_visible(timeout=5000):
                print("Campo de email encontrado")
                email_input.fill("gilmend97@gmail.com")
                time.sleep(1)
                
                # Procura botão de submit
                submit_btn = page.locator("button[type='submit'], button:has-text('Sign up'), button:has-text('Continue')").first
                if submit_btn.is_visible(timeout=5000):
                    print("Botão de submit encontrado")
                    submit_btn.click()
                    time.sleep(3)
                    
                    # Screenshot após submit
                    page.screenshot(path="/tmp/gumroad_after_submit.png")
                    print("Screenshot após submit salvo")
                    
                    # Verifica se precisa de mais informações
                    if page.locator("input[type='password']").first.is_visible(timeout=3000):
                        print("Campo de senha encontrado")
                        page.locator("input[type='password']").first.fill("8#QP%M^4m98@k3Ny")
                        time.sleep(1)
                        
                        # Submit novamente
                        submit_btn = page.locator("button[type='submit'], button:has-text('Create account')").first
                        if submit_btn.is_visible(timeout=3000):
                            submit_btn.click()
                            time.sleep(3)
                            
                            page.screenshot(path="/tmp/gumroad_final.png")
                            print("Screenshot final salvo")
        except Exception as e:
            print(f"Erro: {e}")
            page.screenshot(path="/tmp/gumroad_error.png")
        
        # Mantém o navegador aberto por 10 segundos para ver o resultado
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    signup_gumroad()
