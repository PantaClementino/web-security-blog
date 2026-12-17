#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def create_twitter_with_phone():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        print("=== Criando conta Twitter com telefone ===")
        
        # Vai para Twitter signup
        page.goto("https://twitter.com/i/flow/signup", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        print(f"URL: {page.url}")
        
        # Primeiro passo: preenche email
        email_input = page.locator("input[name='username_or_email']").first
        if email_input.is_visible():
            email_input.fill("gilmend97@gmail.com")
            print("Email preenchido")
            
            # Clica em Next
            next_btn = page.locator("button:visible, div[role='button']:visible").filter(has_text="Next").first
            if next_btn.is_visible():
                print("Clicando em Next...")
                next_btn.click()
                time.sleep(3)
                page.screenshot(path="/tmp/twitter_phone_step.png")
                
                # Agora deve pedir telefone
                phone_input = page.locator("input[type='tel'], input[placeholder*='Phone']").first
                if phone_input.is_visible():
                    phone_input.fill("+34655725179")
                    print("Telefone preenchido: +34655725179")
                    
                    # Clica em Continue
                    continue_btn = page.locator("button:visible, div[role='button']:visible").filter(has_text="Continue").first
                    if continue_btn.is_visible():
                        print("Clicando em Continue...")
                        continue_btn.click()
                        time.sleep(3)
                        page.screenshot(path="/tmp/twitter_after_phone.png")
                        
                        # Pode pedir código de verificação
                        print("\nVerificando próximo passo...")
                        inputs = page.locator("input:visible").all()
                        print(f"Inputs visíveis: {len(inputs)}")
                        
                        for i, inp in enumerate(inputs):
                            inp_type = inp.get_attribute("type") or "text"
                            inp_placeholder = inp.get_attribute("placeholder") or ""
                            print(f"Input {i}: type={inp_type}, placeholder={inp_placeholder}")
                        
                        # Se pedir senha, preenche
                        password_input = page.locator("input[type='password']").first
                        if password_input.is_visible():
                            password_input.fill("8#QP%M^4m98@k3Ny")
                            print("Senha preenchida")
                            
                            # Continua
                            continue_btn = page.locator("button:visible, div[role='button']:visible").filter(has_text="Continue").first
                            if continue_btn.is_visible():
                                continue_btn.click()
                                time.sleep(3)
                                page.screenshot(path="/tmp/twitter_password_done.png")
                        
                        print("\nATENÇÃO: Pode ser necessário código de verificação por SMS!")
                        page.screenshot(path="/tmp/twitter_verify_needed.png")
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    create_twitter_with_phone()
