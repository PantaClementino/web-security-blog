#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def verify_gumroad_and_fix_freelancer():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # 1. Verificar se produto Gumroad está acessível
        print("=== Verificando produto Gumroad ===")
        page.goto("https://gilmend.gumroad.com/l/xlrfit", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        print(f"URL: {page.url}")
        
        # Verifica se ainda diz "not for sale"
        page_text = page.locator("body").inner_text()
        if "not currently for sale" in page_text.lower():
            print("⚠️ Produto ainda não está para venda!")
        else:
            print("✅ Produto parece estar ativo!")
        
        page.screenshot(path="/tmp/gumroad_verify_public.png")
        
        # Pega informações do produto
        title = page.locator("h1, h2").first.inner_text() if page.locator("h1, h2").first.is_visible() else "N/A"
        print(f"Título: {title}")
        
        # 2. Corrigir Freelancer.com
        print("\n=== Corrigindo Freelancer.com ===")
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
        
        # Rola para o checkbox e marca
        checkbox = page.locator("input[type='checkbox']").first
        if checkbox.is_visible():
            checkbox.scroll_into_view_if_needed()
            time.sleep(0.5)
            checkbox.check(force=True)
            print("Checkbox marcado")
        
        time.sleep(1)
        page.screenshot(path="/tmp/freelancer_ready.png")
        
        # Submit
        submit_btn = page.locator("button[type='submit']:visible, button:has-text('Sign up'), button:has-text('Join')").first
        if submit_btn.is_visible():
            print("Clicando em Sign up...")
            submit_btn.click()
            time.sleep(5)
            
            page.screenshot(path="/tmp/freelancer_after_signup.png")
            print(f"URL após signup: {page.url}")
            
            # Verifica próximos passos
            if "verify" in page.url.lower() or "confirm" in page.url.lower():
                print("⚠️ Verificação de email necessária!")
            else:
                print("✅ Signup realizado!")
                
                # Tenta criar perfil
                print("\n=== Criando perfil Freelancer ===")
                time.sleep(2)
                
                # Preenche informações do perfil
                title_input = page.locator("input[placeholder*='title'], input[name='title']").first
                if title_input.is_visible():
                    title_input.fill("Cybersecurity Specialist | Web Application Security Expert")
                    print("Título preenchido")
                    
                    desc_input = page.locator("textarea").first
                    if desc_input.is_visible():
                        desc_input.fill("I am a cybersecurity specialist with expertise in web application security testing and penetration testing. I offer comprehensive security audits, vulnerability assessments, and detailed reporting with remediation guidance.")
                        print("Descrição preenchida")
                        
                        # Salva
                        save_btn = page.locator("button:has-text('Save'), button:has-text('Submit')").first
                        if save_btn.is_visible():
                            save_btn.click()
                            time.sleep(3)
                            print("Perfil criado!")
                            page.screenshot(path="/tmp/freelancer_profile.png")
        
        time.sleep(5)
        browser.close()

if __name__ == "__main__":
    verify_gumroad_and_fix_freelancer()
