#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def create_payhip():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        print("=== Criando conta Payhip ===")
        page.goto("https://payhip.com/", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        # Procura botão de signup
        signup_btn = page.locator("a:has-text('Sign up'), a:has-text('Get started'), button:has-text('Sign up')").first
        if signup_btn.is_visible():
            signup_btn.click()
            time.sleep(3)
            
            print("Página de signup carregada")
            page.screenshot(path="/tmp/payhip_signup_page.png")
            
            # Lista todos os inputs visíveis
            inputs = page.locator("input:visible").all()
            print(f"Inputs visíveis: {len(inputs)}")
            
            for i, inp in enumerate(inputs):
                inp_type = inp.get_attribute("type") or "text"
                inp_name = inp.get_attribute("name") or ""
                inp_placeholder = inp.get_attribute("placeholder") or ""
                print(f"Input {i}: type={inp_type}, name={inp_name}, placeholder={inp_placeholder}")
                
                # Preenche baseado no tipo
                if "email" in inp_name.lower() or inp_type == "email":
                    inp.fill("gilmend97@gmail.com")
                    print("  -> Email preenchido")
                elif "password" in inp_name.lower():
                    inp.fill("8#QP%M^4m98@k3Ny")
                    print("  -> Senha preenchida")
                elif "store" in inp_name.lower() or "shop" in inp_name.lower() or "business" in inp_name.lower():
                    inp.fill("CyberSecPro")
                    print("  -> Nome da loja preenchido")
                elif "name" in inp_name.lower():
                    inp.fill("CyberSec Pro")
                    print("  -> Nome preenchido")
            
            # Submit
            submit_btn = page.locator("button[type='submit']:visible, button:has-text('Create account'), button:has-text('Sign up')").first
            if submit_btn.is_visible():
                submit_btn.click()
                time.sleep(5)
                print("Conta criada!")
                page.screenshot(path="/tmp/payhip_account_created.png")
                
                # Cria produto
                print("\n=== Criando produto ===")
                page.goto("https://payhip.com/client/products", wait_until="networkidle", timeout=30000)
                time.sleep(2)
                
                # Clica em adicionar produto
                add_btn = page.locator("button:has-text('Add'), button:has-text('Create'), a:has-text('Add product')").first
                if add_btn.is_visible():
                    add_btn.click()
                    time.sleep(2)
                    
                    # Seleciona digital
                    digital_opt = page.locator("button:has-text('Digital'), div:has-text('Digital'), a:has-text('Digital')").first
                    if digital_opt.is_visible():
                        digital_opt.click()
                        time.sleep(2)
                        
                        # Preenche nome
                        name_input = page.locator("input[placeholder*='name'], input[name='name']").first
                        if name_input.is_visible():
                            name_input.fill("Cybersecurity Toolkit Pro")
                            print("Nome preenchido")
                            
                            # Preenche preço
                            price_input = page.locator("input[placeholder*='price'], input[name='price'], input[type='number']").first
                            if price_input.is_visible():
                                price_input.fill("79.99")
                                print("Preço preenchido")
                                
                                # Upload
                                file_input = page.locator("input[type='file']").first
                                if file_input.is_visible():
                                    file_input.set_input_files("/tmp/cybersecurity_toolkit_complete.zip")
                                    time.sleep(3)
                                    print("Arquivo enviado")
                                    
                                    # Descrição
                                    desc_input = page.locator("textarea").first
                                    if desc_input.is_visible():
                                        desc_input.fill("Professional cybersecurity toolkit with 6 powerful tools for security researchers and developers.")
                                        print("Descrição preenchida")
                                        
                                        # Publica
                                        publish_btn = page.locator("button:has-text('Publish'), button:has-text('Save'), button:has-text('Create product')").first
                                        if publish_btn.is_visible():
                                            publish_btn.click()
                                            time.sleep(3)
                                            print("Produto publicado no Payhip!")
                                            page.screenshot(path="/tmp/payhip_product_published.png")
                                            print(f"URL: {page.url}")
        else:
            print("Botão de signup não encontrado")
            page.screenshot(path="/tmp/payhip_no_signup.png")
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    create_payhip()
