#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def create_fiverr_v2():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        print("=== Criando conta Fiverr ===")
        
        # Vai para a página principal primeiro
        page.goto("https://www.fiverr.com/", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        # Procura botão de join
        join_btn = page.locator("a:has-text('Join'), button:has-text('Join')").first
        if join_btn.is_visible():
            print("Botão Join encontrado, clicando...")
            join_btn.click()
            time.sleep(3)
            
            page.screenshot(path="/tmp/fiverr_join_modal.png")
            
            # Agora lista os inputs
            inputs = page.locator("input:visible").all()
            print(f"Inputs visíveis após clique: {len(inputs)}")
            
            for i, inp in enumerate(inputs):
                inp_type = inp.get_attribute("type") or "text"
                inp_name = inp.get_attribute("name") or ""
                inp_placeholder = inp.get_attribute("placeholder") or ""
                print(f"Input {i}: type={inp_type}, name={inp_name}, placeholder={inp_placeholder}")
                
                # Preenche baseado no placeholder ou tipo
                if "email" in inp_placeholder.lower() or inp_type == "email":
                    inp.fill("gilmend97@gmail.com")
                    print("  -> Email preenchido")
                elif "password" in inp_placeholder.lower():
                    inp.fill("8#QP%M^4m98@k3Ny")
                    print("  -> Senha preenchida")
                elif "username" in inp_placeholder.lower():
                    inp.fill("cybersecpro")
                    print("  -> Username preenchido")
            
            # Submit
            submit_btn = page.locator("button[type='submit']:visible, button:has-text('Continue'), button:has-text('Join')").first
            if submit_btn.is_visible():
                print("\nClicando em submit...")
                submit_btn.click()
                time.sleep(5)
                
                page.screenshot(path="/tmp/fiverr_after_signup.png")
                print("Signup concluído!")
                
                # Verifica se precisa de verificação
                if "verify" in page.url.lower():
                    print("ATENÇÃO: Verificação de email necessária!")
                else:
                    # Cria gig
                    print("\n=== Criando Gig ===")
                    time.sleep(2)
                    page.goto("https://www.fiverr.com/manage_gigs/create", wait_until="networkidle", timeout=30000)
                    time.sleep(3)
                    
                    page.screenshot(path="/tmp/fiverr_gig_creation.png")
                    
                    # Preenche formulário do gig
                    title_input = page.locator("input").first
                    if title_input.is_visible():
                        title_input.fill("I will perform professional web application security testing")
                        print("Título preenchido")
                        
                        # Continua preenchendo...
                        desc_input = page.locator("textarea").first
                        if desc_input.is_visible():
                            desc_input.fill("Professional security testing for web applications. Detailed vulnerability assessment with remediation recommendations.")
                            print("Descrição preenchida")
                            
                            price_input = page.locator("input[type='number']").first
                            if price_input.is_visible():
                                price_input.fill("500")
                                print("Preço: $500")
                                
                                # Publica
                                publish_btn = page.locator("button:has-text('Publish')").first
                                if publish_btn.is_visible():
                                    publish_btn.click()
                                    time.sleep(3)
                                    print("Gig publicado!")
                                    page.screenshot(path="/tmp/fiverr_gig_live.png")
        else:
            print("Botão Join não encontrado")
            page.screenshot(path="/tmp/fiverr_no_join.png")
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    create_fiverr_v2()
