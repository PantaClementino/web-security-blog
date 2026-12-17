#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def fix_gumroad_and_freelancer():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # 1. Login no Gumroad e publicar produto
        print("=== Login Gumroad e Publicar Produto ===")
        page.goto("https://app.gumroad.com/login", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        page.locator("input[type='email'], input[name='email']").first.fill("gilmend97@gmail.com")
        time.sleep(0.3)
        page.locator("input[type='password']").first.fill("8#QP%M^4m98@k3Ny")
        time.sleep(0.3)
        page.locator("button[type='submit']").first.click()
        time.sleep(3)
        
        print(f"URL: {page.url}")
        
        # Vai para edição do produto
        page.goto("https://gumroad.com/products/xlrfit/edit/content", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        page.screenshot(path="/tmp/gumroad_edit_product.png")
        
        # Verifica status do produto
        print("Verificando status do produto...")
        
        # Procura botão de publicar
        publish_btn = page.locator("button:has-text('Publish'), button:has-text('Resume'), button:has-text('Publish for sale')").first
        if publish_btn.is_visible():
            print(f"Botão publicar encontrado!")
            publish_btn.click()
            time.sleep(3)
            page.screenshot(path="/tmp/gumroad_published.png")
            print("Produto publicado!")
        else:
            # Lista todos os botões
            buttons = page.locator("button:visible").all()
            print(f"Botões visíveis: {len(buttons)}")
            for i, btn in enumerate(buttons[:20]):
                try:
                    text = btn.inner_text()
                    print(f"  Button {i}: '{text[:60]}'")
                except:
                    pass
        
        # Tenta navegar para a página de edição
        page.goto("https://app.gumroad.com/products/xlrfit/edit", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        page.screenshot(path="/tmp/gumroad_edit_page.png")
        
        # Lista todos os botões e links
        buttons = page.locator("button:visible, a:visible").all()
        print(f"\nElementos visíveis na edição:")
        for i, btn in enumerate(buttons[:30]):
            try:
                text = btn.inner_text()
                href = btn.get_attribute("href") or ""
                if text and len(text) < 100:
                    print(f"  {i}: '{text[:60]}' -> {href}")
            except:
                pass
        
        # 2. Completar Freelancer.com
        print("\n=== Completando Freelancer.com ===")
        page.goto("https://www.freelancer.com/signup", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        # Preenche formulário
        inputs = page.locator("input:visible").all()
        for inp in inputs:
            inp_type = inp.get_attribute("type") or "text"
            inp_placeholder = inp.get_attribute("placeholder") or ""
            
            if "first" in inp_placeholder.lower():
                inp.fill("Cyber")
                print("Primeiro nome preenchido")
            elif "last" in inp_placeholder.lower():
                inp.fill("Sec Pro")
                print("Último nome preenchido")
            elif "email" in inp_placeholder.lower() or inp_type == "email":
                inp.fill("gilmend97@gmail.com")
                print("Email preenchido")
            elif "password" in inp_placeholder.lower():
                inp.fill("8#QP%M^4m98@k3Ny")
                print("Senha preenchida")
            elif inp_type == "checkbox":
                inp.check()
                print("Checkbox marcado")
        
        time.sleep(1)
        page.screenshot(path="/tmp/freelancer_filled.png")
        
        # Submit
        submit_btn = page.locator("button[type='submit']:visible, button:has-text('Sign up'), button:has-text('Join')").first
        if submit_btn.is_visible():
            print("Clicando em Sign up...")
            submit_btn.click()
            time.sleep(5)
            
            page.screenshot(path="/tmp/freelancer_after_signup.png")
            print(f"URL após signup: {page.url}")
            
            # Verifica próximos passos
            inputs = page.locator("input:visible, select:visible").all()
            print(f"Inputs após signup: {len(inputs)}")
            for i, inp in enumerate(inputs[:10]):
                inp_type = inp.get_attribute("type") or "text"
                inp_placeholder = inp.get_attribute("placeholder") or ""
                print(f"  Input {i}: type={inp_type}, placeholder={inp_placeholder}")
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    fix_gumroad_and_freelancer()
