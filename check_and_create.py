#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def check_gumroad_and_create_more():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Verifica produto Gumroad
        print("=== Verificando produto Gumroad ===")
        page.goto("https://gilmend.gumroad.com/l/xlrfit", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        # Captura informações
        title = page.locator("h1, h2").first.inner_text() if page.locator("h1, h2").first.is_visible() else "N/A"
        print(f"Título: {title}")
        
        # Procura preço
        price_text = page.locator("text=/\\$|€|\\d+/").first.inner_text() if page.locator("text=/\\$|€|\\d+/").first.is_visible() else "N/A"
        print(f"Preço visível: {price_text}")
        
        page.screenshot(path="/tmp/gumroad_verify.png")
        print("Screenshot salvo")
        
        # Cria conta no Payhip
        print("\n=== Criando conta Payhip ===")
        page.goto("https://payhip.com/signup", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        try:
            # Preenche formulário
            inputs = page.locator("input:visible").all()
            print(f"Inputs visíveis: {len(inputs)}")
            
            for i, inp in enumerate(inputs):
                inp_type = inp.get_attribute("type") or "text"
                inp_name = inp.get_attribute("name") or ""
                print(f"Input {i}: type={inp_type}, name={inp_name}")
                
                if "email" in inp_name.lower() or inp_type == "email":
                    inp.fill("gilmend97@gmail.com")
                elif "password" in inp_name.lower():
                    inp.fill("8#QP%M^4m98@k3Ny")
                elif "store" in inp_name.lower() or "shop" in inp_name.lower():
                    inp.fill("CyberSecPro")
            
            # Submit
            submit_btn = page.locator("button[type='submit']:visible").first
            if submit_btn.is_visible():
                submit_btn.click()
                time.sleep(3)
                print("Conta Payhip criada!")
                page.screenshot(path="/tmp/payhip_created.png")
                
                # Cria produto
                print("\n=== Criando produto Payhip ===")
                page.goto("https://payhip.com/client/products", wait_until="networkidle", timeout=30000)
                time.sleep(2)
                
                # Clica em adicionar produto
                add_btn = page.locator("button:has-text('Add'), button:has-text('Create'), a:has-text('Add')").first
                if add_btn.is_visible():
                    add_btn.click()
                    time.sleep(2)
                    
                    # Seleciona digital
                    digital_opt = page.locator("button:has-text('Digital'), div:has-text('Digital product')").first
                    if digital_opt.is_visible():
                        digital_opt.click()
                        time.sleep(2)
                        
                        # Preenche detalhes
                        name_input = page.locator("input[placeholder*='name'], input[name='name']").first
                        if name_input.is_visible():
                            name_input.fill("Cybersecurity Toolkit Pro")
                            
                            price_input = page.locator("input[placeholder*='price'], input[name='price']").first
                            if price_input.is_visible():
                                price_input.fill("79.99")
                                
                                # Upload
                                file_input = page.locator("input[type='file']").first
                                if file_input.is_visible():
                                    file_input.set_input_files("/tmp/cybersecurity_toolkit_complete.zip")
                                    time.sleep(3)
                                    
                                    # Publica
                                    publish_btn = page.locator("button:has-text('Publish'), button:has-text('Save')").first
                                    if publish_btn.is_visible():
                                        publish_btn.click()
                                        time.sleep(3)
                                        print("Produto Payhip publicado!")
                                        page.screenshot(path="/tmp/payhip_product.png")
        except Exception as e:
            print(f"Erro: {e}")
            page.screenshot(path="/tmp/payhip_error.png")
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    check_gumroad_and_create_more()
