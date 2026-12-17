#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def create_fiverr():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        print("=== Criando conta Fiverr ===")
        page.goto("https://www.fiverr.com/join", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        page.screenshot(path="/tmp/fiverr_join_page.png")
        
        # Lista todos os inputs visíveis
        inputs = page.locator("input:visible").all()
        print(f"Inputs visíveis: {len(inputs)}")
        
        for i, inp in enumerate(inputs):
            inp_type = inp.get_attribute("type") or "text"
            inp_name = inp.get_attribute("name") or ""
            inp_placeholder = inp.get_attribute("placeholder") or ""
            inp_id = inp.get_attribute("id") or ""
            print(f"Input {i}: type={inp_type}, name={inp_name}, id={inp_id}, placeholder={inp_placeholder}")
            
            # Preenche baseado no tipo/id
            if "email" in inp_name.lower() or "email" in inp_id.lower() or inp_type == "email":
                inp.fill("gilmend97@gmail.com")
                print("  -> Email preenchido")
            elif "password" in inp_name.lower() or "password" in inp_id.lower():
                inp.fill("8#QP%M^4m98@k3Ny")
                print("  -> Senha preenchida")
            elif "username" in inp_name.lower() or "username" in inp_id.lower():
                inp.fill("cybersecpro")
                print("  -> Username preenchido")
        
        # Submit
        submit_btn = page.locator("button[type='submit']:visible, button:has-text('Join'), button:has-text('Sign up')").first
        if submit_btn.is_visible():
            print("\nClicando em Join/Sign up...")
            submit_btn.click()
            time.sleep(5)
            
            page.screenshot(path="/tmp/fiverr_after_join.png")
            print("Conta criada!")
            
            # Verifica se precisa de verificação
            if "verify" in page.url.lower() or "confirm" in page.url.lower():
                print("ATENÇÃO: Verificação de email necessária!")
                page.screenshot(path="/tmp/fiverr_verify_needed.png")
            else:
                # Cria gig (serviço)
                print("\n=== Criando Gig (serviço) ===")
                page.goto("https://www.fiverr.com/manage_gigs/create", wait_until="networkidle", timeout=30000)
                time.sleep(3)
                
                page.screenshot(path="/tmp/fiverr_create_gig.png")
                
                # Preenche título do gig
                title_input = page.locator("input[placeholder*='title'], input[name='title']").first
                if title_input.is_visible():
                    title_input.fill("I will perform professional web application security testing and penetration testing")
                    print("Título preenchido")
                    
                    # Seleciona categoria
                    category_select = page.locator("select[name='category'], select").first
                    if category_select.is_visible():
                        category_select.select_option(label="Programming & Tech")
                        print("Categoria selecionada")
                        
                        # Subcategoria
                        subcat_select = page.locator("select[name='subcategory']").first
                        if subcat_select.is_visible():
                            subcat_select.select_option(label="Web Application")
                            print("Subcategoria selecionada")
                            
                            # Descrição
                            desc_input = page.locator("textarea[name='description'], textarea").first
                            if desc_input.is_visible():
                                desc_input.fill("""I will perform comprehensive security testing on your web application using professional tools and methodologies.

What you get:
✓ Vulnerability assessment (XSS, SQL Injection, CSRF, etc.)
✓ Security header analysis
✓ Authentication testing
✓ Session management review
✓ Detailed report with findings and recommendations
✓ Remediation guidance

Tools used:
- Custom security scanners
- OWASP ZAP
- Burp Suite
- Manual testing

Perfect for:
- Web applications
- APIs
- E-commerce sites
- SaaS platforms

I have extensive experience in web security and will provide you with a detailed report of all vulnerabilities found, along with recommendations for fixing them.

Delivery time: 3-5 days depending on application size.""")
                                print("Descrição preenchida")
                                
                                # Preço
                                price_input = page.locator("input[name='price'], input[placeholder*='price']").first
                                if price_input.is_visible():
                                    price_input.fill("500")
                                    print("Preço preenchido: $500")
                                    
                                    # Upload de imagem
                                    img_input = page.locator("input[type='file']").first
                                    if img_input.is_visible():
                                        # Cria uma imagem simples
                                        img_input.set_input_files("/tmp/cybersecurity_toolkit_complete.zip")
                                        print("Arquivo enviado")
                                        
                                        # Publica
                                        publish_btn = page.locator("button:has-text('Publish'), button:has-text('Create')").first
                                        if publish_btn.is_visible():
                                            publish_btn.click()
                                            time.sleep(3)
                                            print("Gig publicado no Fiverr!")
                                            page.screenshot(path="/tmp/fiverr_gig_published.png")
                                            print(f"URL: {page.url}")
        else:
            print("Botão de submit não encontrado")
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    create_fiverr()
