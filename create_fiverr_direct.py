#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def create_fiverr_direct():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        print("=== Criando conta Fiverr - URL direto ===")
        
        # Vai direto para signup
        page.goto("https://www.fiverr.com/signup", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        print(f"URL atual: {page.url}")
        page.screenshot(path="/tmp/fiverr_signup_direct.png")
        
        # Lista TODOS os elementos interativos
        all_elements = page.locator("input, button, a, select").all()
        print(f"Total de elementos interativos: {len(all_elements)}")
        
        for i, elem in enumerate(all_elements[:30]):  # Primeiros 30
            try:
                tag = elem.evaluate("el => el.tagName")
                elem_type = elem.get_attribute("type") or ""
                elem_text = elem.inner_text()[:50] if tag != "INPUT" else ""
                elem_placeholder = elem.get_attribute("placeholder") or ""
                is_visible = elem.is_visible()
                
                if is_visible:
                    print(f"{i}: {tag} type={elem_type} text='{elem_text}' placeholder='{elem_placeholder}'")
                    
                    # Preenche inputs
                    if tag == "INPUT" and is_visible:
                        if "email" in elem_placeholder.lower() or elem_type == "email":
                            elem.fill("gilmend97@gmail.com")
                            print("  -> Email preenchido")
                        elif "password" in elem_placeholder.lower():
                            elem.fill("8#QP%M^4m98@k3Ny")
                            print("  -> Senha preenchida")
                        elif "username" in elem_placeholder.lower():
                            elem.fill("cybersecpro")
                            print("  -> Username preenchido")
            except Exception as e:
                pass
        
        # Tenta encontrar botão de submit
        buttons = page.locator("button:visible").all()
        for btn in buttons:
            try:
                btn_text = btn.inner_text()
                if "join" in btn_text.lower() or "sign up" in btn_text.lower() or "continue" in btn_text.lower():
                    print(f"\nBotão encontrado: '{btn_text}'")
                    btn.click()
                    time.sleep(5)
                    page.screenshot(path="/tmp/fiverr_after_click.png")
                    print("Clique realizado!")
                    break
            except:
                pass
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    create_fiverr_direct()
