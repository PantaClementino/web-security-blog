#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def create_upwork():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        print("=== Criando conta Upwork ===")
        
        # Vai para signup do Upwork
        page.goto("https://www.upwork.com/nx/signup/", wait_until="networkidle", timeout=30000)
        time.sleep(3)
        
        print(f"URL atual: {page.url}")
        page.screenshot(path="/tmp/upwork_signup.png")
        
        # Lista elementos visíveis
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
            elif "first" in inp_name.lower():
                inp.fill("Cyber")
                print("  -> Primeiro nome preenchido")
            elif "last" in inp_name.lower():
                inp.fill("Sec Pro")
                print("  -> Último nome preenchido")
        
        # Submit
        buttons = page.locator("button:visible").all()
        for btn in buttons:
            try:
                btn_text = btn.inner_text()
                if "create" in btn_text.lower() or "sign up" in btn_text.lower() or "continue" in btn_text.lower():
                    print(f"\nBotão encontrado: '{btn_text}'")
                    btn.click()
                    time.sleep(5)
                    page.screenshot(path="/tmp/upwork_after_signup.png")
                    print("Signup realizado!")
                    
                    # Cria perfil
                    print("\n=== Criando perfil ===")
                    time.sleep(2)
                    
                    # Preenche título profissional
                    title_input = page.locator("input[placeholder*='title'], input[name='title']").first
                    if title_input.is_visible():
                        title_input.fill("Cybersecurity Specialist | Web Application Security Expert")
                        print("Título preenchido")
                        
                        # Preenche descrição
                        desc_input = page.locator("textarea").first
                        if desc_input.is_visible():
                            desc_input.fill("""I am a cybersecurity specialist with expertise in web application security testing and penetration testing.

Services I offer:
✓ Comprehensive security audits
✓ Vulnerability assessment (XSS, SQL Injection, CSRF, etc.)
✓ Security header analysis
✓ Authentication and session testing
✓ Detailed reporting with remediation guidance
✓ Security consulting

Tools I use:
- Custom Python security tools
- OWASP ZAP
- Burp Suite
- Nmap
- Custom reconnaissance tools

I have developed 6 professional cybersecurity tools that I use for testing, including web security scanners, API security toolkits, and reconnaissance tools.

Perfect for:
- Web applications
- APIs
- E-commerce platforms
- SaaS products
- Startups needing security review

I provide detailed reports with clear explanations of vulnerabilities and step-by-step remediation guidance.""")
                            print("Descrição preenchida")
                            
                            # Salva
                            save_btn = page.locator("button:has-text('Save'), button:has-text('Submit')").first
                            if save_btn.is_visible():
                                save_btn.click()
                                time.sleep(3)
                                print("Perfil criado!")
                                page.screenshot(path="/tmp/upwork_profile_created.png")
                                print(f"URL: {page.url}")
                    break
            except:
                pass
        
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    create_upwork()
