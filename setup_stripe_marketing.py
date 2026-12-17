#!/usr/bin/env python3
import os
os.environ['DISPLAY'] = ':0'

from playwright.sync_api import sync_playwright
import time

def setup_stripe_and_marketing():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # 1. Verifica conta Gumroad e configurações
        print("=== Verificando conta Gumroad ===")
        page.goto("https://app.gumroad.com/settings", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        page.screenshot(path="/tmp/gumroad_settings.png")
        print(f"URL: {page.url}")
        
        # Verifica se precisa de informações de pagamento
        alerts = page.locator("[class*='alert'], [class*='warning'], [class*='error']").all()
        for alert in alerts:
            try:
                text = alert.inner_text()
                if text:
                    print(f"Alerta: {text[:100]}")
            except:
                pass
        
        # 2. Tenta acessar Stripe via Google
        print("\n=== Acessando Stripe via Google ===")
        page.goto("https://www.google.com", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        
        # Pesquisa por Stripe
        search_box = page.locator("input[name='q'], textarea[name='q']").first
        if search_box.is_visible():
            search_box.fill("stripe login")
            search_box.press("Enter")
            time.sleep(3)
            
            # Clica no primeiro resultado
            first_result = page.locator("a:has-text('Stripe')").first
            if first_result.is_visible():
                first_result.click()
                time.sleep(3)
                
                page.screenshot(path="/tmp/stripe_login.png")
                print(f"URL Stripe: {page.url}")
                
                # Tenta fazer login
                email_input = page.locator("input[type='email'], input[name='email']").first
                if email_input.is_visible():
                    email_input.fill("gilmend97@gmail.com")
                    time.sleep(0.5)
                    
                    password_input = page.locator("input[type='password']").first
                    if password_input.is_visible():
                        password_input.fill("8#QP%M^4m98@k3Ny")
                        time.sleep(0.5)
                        
                        login_btn = page.locator("button[type='submit']").first
                        if login_btn.is_visible():
                            login_btn.click()
                            time.sleep(3)
                            
                            page.screenshot(path="/tmp/stripe_logged_in.png")
                            print("Login Stripe realizado!")
        
        # 3. Cria conteúdo de marketing
        print("\n=== Criando conteúdo de marketing ===")
        
        # Cria post para Reddit
        reddit_post = """# 🛡️ Professional Cybersecurity Toolkit - Now Available!

Hey r/netsec and r/bugbounty!

I've just released a comprehensive cybersecurity toolkit with 6 professional tools I've developed for security testing:

**What's included:**
- 🔍 **Web Security Scanner** - Detect XSS, SQLi, CSRF, and more
- 🔌 **API Security Toolkit** - Test API vulnerabilities
- 🌐 **Recon Tool** - Subdomain discovery and enumeration  
- 🚪 **Port Scanner** - Fast and efficient port scanning
- 📊 **Header Analyzer** - Analyze HTTP security headers
- 🔐 **Password Tool** - Password strength analysis

**Perfect for:**
- Security researchers
- Pentesters
- Bug bounty hunters
- Developers who care about security
- Students learning about web security

**Get it here:** https://gilmend.gumroad.com/l/xlrfit

All tools are Python-based with easy CLI interfaces and comprehensive documentation.

Happy to answer any questions! 🔒"""

        # Salva o post
        with open("/tmp/reddit_post.md", "w") as f:
            f.write(reddit_post)
        print("Post para Reddit criado: /tmp/reddit_post.md")
        
        # Cria post para Twitter
        twitter_post = """🚀 Just launched my Professional Cybersecurity Toolkit!

6 powerful tools for security testing:
✓ Web Security Scanner
✓ API Security Toolkit  
✓ Recon Tool
✓ Port Scanner
✓ Header Analyzer
✓ Password Tool

Get it now: https://gilmend.gumroad.com/l/xlrfit

#cybersecurity #pentesting #bugbounty #security"""

        with open("/tmp/twitter_post.txt", "w") as f:
            f.write(twitter_post)
        print("Post para Twitter criado: /tmp/twitter_post.txt")
        
        # Cria post para LinkedIn
        linkedin_post = """🔐 Excited to announce the launch of my Professional Cybersecurity Toolkit!

After months of development, I've packaged 6 powerful security testing tools into a comprehensive suite:

• Web Security Scanner - Detect vulnerabilities like XSS, SQL injection, CSRF
• API Security Toolkit - Comprehensive API testing
• Recon Tool - Subdomain discovery and enumeration
• Port Scanner - Fast network reconnaissance
• Header Analyzer - HTTP security header analysis
• Password Tool - Password strength assessment

Perfect for:
- Security professionals
- Penetration testers
- Bug bounty hunters
- Developers
- Security students

All tools are Python-based with CLI interfaces and full documentation.

👉 Get it here: https://gilmend.gumroad.com/l/xlrfit

#CyberSecurity #PenetrationTesting #BugBounty #SecurityTools #InfoSec"""

        with open("/tmp/linkedin_post.txt", "w") as f:
            f.write(linkedin_post)
        print("Post para LinkedIn criado: /tmp/linkedin_post.txt")
        
        print("\n=== Conteúdo de marketing criado com sucesso! ===")
        print("Próximos passos:")
        print("1. Publicar posts em Reddit, Twitter, LinkedIn")
        print("2. Compartilhar em fóruns de segurança")
        print("3. Criar tutoriais em vídeo")
        print("4. Escrever artigos técnicos")
        
        time.sleep(5)
        browser.close()

if __name__ == "__main__":
    setup_stripe_and_marketing()
