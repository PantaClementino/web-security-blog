import os
import re

def add_meta_tags(filename, title, description, url):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Verificar se já tem OG tags
    if 'og:title' in content:
        print(f"{filename} já tem OG tags")
        return
    
    # Meta tags para adicionar
    meta_tags = f'''    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:type" content="article">
    <meta property="og:url" content="{url}">
    <meta property="og:site_name" content="Web Security Blog">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="author" content="Security Researcher">
    <link rel="canonical" href="{url}">'''
    
    # Inserir antes de </head>
    content = content.replace('</head>', meta_tags + '\n</head>')
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ {filename} atualizado")

# Atualizar cada página
pages = {
    'index.html': ('Web Security Blog - Free Guides & Tutorials', 
                   'Learn web security, pentesting, and bug bounty with free guides and tutorials',
                   'https://pantaclementino.github.io/web-security-blog/'),
    'article2.html': ('Complete Web Security Testing Guide',
                      'Comprehensive guide to web application security testing with practical examples',
                      'https://pantaclementino.github.io/web-security-blog/article2.html'),
    'article3.html': ('10 Critical Security Mistakes Developers Make',
                      'Common security mistakes and how to avoid them',
                      'https://pantaclementino.github.io/web-security-blog/article3.html'),
    'article4.html': ('Bug Bounty Hunting Guide for Beginners',
                      'Start your bug bounty journey with this comprehensive guide',
                      'https://pantaclementino.github.io/web-security-blog/article4.html'),
    'article5.html': ('Advanced Web Security Testing Techniques',
                      'Advanced security testing methods for experienced researchers',
                      'https://pantaclementino.github.io/web-security-blog/article5.html'),
    'products.html': ('Security Tools & Templates',
                      'Professional security testing templates and tools',
                      'https://pantaclementino.github.io/web-security-blog/products.html'),
    'free-checklist.html': ('Free Web Security Checklist (200+ Items)',
                            'Download the complete web security testing checklist for free',
                            'https://pantaclementino.github.io/web-security-blog/free-checklist.html'),
    'premium-checklist.html': ('Premium Security Testing Toolkit',
                               'Professional security testing templates and checklists',
                               'https://pantaclementino.github.io/web-security-blog/premium-checklist.html')
}

for filename, (title, desc, url) in pages.items():
    if os.path.exists(filename):
        add_meta_tags(filename, title, desc, url)
    else:
        print(f"❌ {filename} não encontrado")

print("\n✅ Todas as páginas atualizadas com meta tags SEO!")
