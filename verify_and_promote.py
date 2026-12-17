#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def verify_gumroad_and_promote():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        print("=== Verificando produto Gumroad ===")
        
        # Verifica se o produto está acessível
        page.goto("https://gilmend.gumroad.com/l/xlrfit", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        print(f"URL: {page.url}")
        page.screenshot(path="/tmp/gumroad_product_check.png")
        
        # Pega informações
        title = page.locator("h1").first.inner_text() if page.locator("h1").first.is_visible() else "N/A"
        print(f"Título: {title}")
        
        # Procura preço
        price_elements = page.locator("text=/\\$|€|\\d+/").all()
        for elem in price_elements[:5]:
            try:
                text = elem.inner_text()
                if any(c.isdigit() for c in text) and len(text) < 20:
                    print(f"Preço encontrado: {text}")
                    break
            except:
                pass
        
        print("\n=== Tentando criar post no Twitter ===")
        
        # Vai para Twitter
        page.goto("https://twitter.com/i/flow/signup", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        print(f"URL Twitter: {page.url}")
        page.screenshot(path="/tmp/twitter_signup.png")
        
        # Lista elementos
        inputs = page.locator("input:visible").all()
        print(f"Inputs visíveis: {len(inputs)}")
        
        for i, inp in enumerate(inputs):
            inp_type = inp.get_attribute("type") or "text"
            inp_placeholder = inp.get_attribute("placeholder") or ""
            print(f"Input {i}: type={inp_type}, placeholder={inp_placeholder}")
            
            if "email" in inp_placeholder.lower() or inp_type == "email":
                inp.fill("gilmend97@gmail.com")
                print("  -> Email preenchido")
            elif "password" in inp_placeholder.lower():
                inp.fill("8#QP%M^4m98@k3Ny")
                print("  -> Senha preenchida")
        
        # Tenta encontrar botão
        buttons = page.locator("button:visible, div[role='button']:visible").all()
        for btn in buttons[:10]:
            try:
                btn_text = btn.inner_text()
                if "sign up" in btn_text.lower() or "next" in btn_text.lower():
                    print(f"\nBotão: '{btn_text}'")
                    btn.click()
                    time.sleep(3)
                    page.screenshot(path="/tmp/twitter_after_click.png")
                    break
            except:
                pass
        
        print("\n=== Tentando Reddit ===")
        
        # Vai para Reddit
        page.goto("https://www.reddit.com/register/", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        print(f"URL Reddit: {page.url}")
        page.screenshot(path="/tmp/reddit_signup.png")
        
        # Lista elementos
        inputs = page.locator("input:visible").all()
        print(f"Inputs visíveis: {len(inputs)}")
        
        for i, inp in enumerate(inputs):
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
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    verify_gumroad_and_promote()
