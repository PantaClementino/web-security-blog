#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def create_twitter_account():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        print("=== Criando conta Twitter ===")
        
        # Vai para Twitter signup
        page.goto("https://twitter.com/i/flow/signup", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        print(f"URL: {page.url}")
        page.screenshot(path="/tmp/twitter_signup_start.png")
        
        # Lista elementos
        inputs = page.locator("input:visible").all()
        print(f"Inputs visíveis: {len(inputs)}")
        
        # Primeiro passo: preenche email/username
        email_input = page.locator("input[name='username_or_email']").first
        if email_input.is_visible():
            email_input.fill("gilmend97@gmail.com")
            print("  -> Email preenchido")
            
            # Clica em Next
            next_btn = page.locator("button:visible, div[role='button']:visible").filter(has_text="Next").first
            if next_btn.is_visible():
                print("Clicando em Next...")
                next_btn.click()
                time.sleep(3)
                page.screenshot(path="/tmp/twitter_step1.png")
        
        # Procura botão Next/Continue
        buttons = page.locator("button:visible, div[role='button']:visible").all()
        for btn in buttons:
            try:
                btn_text = btn.inner_text()
                if "next" in btn_text.lower() or "continue" in btn_text.lower():
                    print(f"\nClicando em: '{btn_text}'")
                    btn.click()
                    time.sleep(3)
                    page.screenshot(path="/tmp/twitter_step1.png")
                    break
            except:
                pass
        
        # Continua o fluxo
        time.sleep(2)
        inputs = page.locator("input:visible").all()
        print(f"\nApós clique - Inputs visíveis: {len(inputs)}")
        
        for i, inp in enumerate(inputs):
            inp_type = inp.get_attribute("type") or "text"
            inp_placeholder = inp.get_attribute("placeholder") or ""
            print(f"Input {i}: type={inp_type}, placeholder={inp_placeholder}")
            
            if "email" in inp_placeholder.lower() or "phone" in inp_placeholder.lower():
                inp.fill("gilmend97@gmail.com")
                print("  -> Email preenchido")
            elif "password" in inp_placeholder.lower():
                inp.fill("8#QP%M^4m98@k3Ny")
                print("  -> Senha preenchida")
        
        # Continua clicando em Next
        buttons = page.locator("button:visible, div[role='button']:visible").all()
        for btn in buttons:
            try:
                btn_text = btn.inner_text()
                if "next" in btn_text.lower() or "continue" in btn_text.lower():
                    print(f"\nClicando em: '{btn_text}'")
                    btn.click()
                    time.sleep(3)
                    page.screenshot(path="/tmp/twitter_step2.png")
                    break
            except:
                pass
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    create_twitter_account()
