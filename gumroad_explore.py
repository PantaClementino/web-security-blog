#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def explore_and_create():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Login
        print("Fazendo login...")
        page.goto("https://app.gumroad.com/login", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        # Encontra campos de login
        email_input = page.locator("input[type='email'], input[name='email']").first
        email_input.fill("gilmend97@gmail.com")
        time.sleep(0.5)
        
        password_input = page.locator("input[type='password']").first
        password_input.fill("8#QP%M^4m98@k3Ny")
        time.sleep(0.5)
        
        # Encontra botão de submit do formulário
        login_btn = page.locator("button[type='submit'], input[type='submit']").first
        login_btn.click()
        time.sleep(3)
        
        print("Login realizado, navegando para novo produto...")
        page.goto("https://app.gumroad.com/products/new", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        # Explora a página
        print("\n=== Explorando página ===")
        
        # Lista todos os inputs
        inputs = page.locator("input").all()
        print(f"Total de inputs encontrados: {len(inputs)}")
        
        for i, inp in enumerate(inputs[:20]):  # Limita a 20 para não poluir
            try:
                input_type = inp.get_attribute("type") or "text"
                input_name = inp.get_attribute("name") or ""
                input_placeholder = inp.get_attribute("placeholder") or ""
                is_visible = inp.is_visible()
                if is_visible:
                    print(f"Input {i}: type={input_type}, name={input_name}, placeholder={input_placeholder}")
            except:
                pass
        
        # Lista todos os textareas
        textareas = page.locator("textarea").all()
        print(f"\nTotal de textareas encontrados: {len(textareas)}")
        
        for i, ta in enumerate(textareas):
            try:
                ta_name = ta.get_attribute("name") or ""
                ta_placeholder = ta.get_attribute("placeholder") or ""
                is_visible = ta.is_visible()
                if is_visible:
                    print(f"Textarea {i}: name={ta_name}, placeholder={ta_placeholder}")
            except:
                pass
        
        # Lista todos os buttons visíveis
        buttons = page.locator("button:visible").all()
        print(f"\nTotal de buttons visíveis encontrados: {len(buttons)}")
        
        for i, btn in enumerate(buttons[:20]):  # Limita a 20
            try:
                btn_text = btn.inner_text() or ""
                btn_type = btn.get_attribute("type") or ""
                print(f"Button {i}: text='{btn_text[:50]}', type={btn_type}")
            except:
                pass
        
        # Tira screenshot
        page.screenshot(path="/tmp/gumroad_explore.png", full_page=True)
        print("\nScreenshot completo salvo em /tmp/gumroad_explore.png")
        
        time.sleep(15)
        browser.close()

if __name__ == "__main__":
    explore_and_create()
