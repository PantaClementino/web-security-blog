import os
import re

pages = {
    'index.html': 'https://pantaclementino.github.io/web-security-blog/',
    'article2.html': 'https://pantaclementino.github.io/web-security-blog/article2.html',
    'article3.html': 'https://pantaclementino.github.io/web-security-blog/article3.html',
    'article4.html': 'https://pantaclementino.github.io/web-security-blog/article4.html',
    'article5.html': 'https://pantaclementino.github.io/web-security-blog/article5.html',
    'products.html': 'https://pantaclementino.github.io/web-security-blog/products.html',
    'free-checklist.html': 'https://pantaclementino.github.io/web-security-blog/free-checklist.html',
    'premium-checklist.html': 'https://pantaclementino.github.io/web-security-blog/premium-checklist.html'
}

for filename, url in pages.items():
    if not os.path.exists(filename):
        continue
    
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Verificar se já tem canonical
    if '<link rel="canonical"' in content:
        print(f"{filename} já tem canonical")
        continue
    
    # Adicionar canonical
    canonical = f'    <link rel="canonical" href="{url}">\n'
    content = content.replace('</head>', canonical + '</head>')
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ {filename} - canonical adicionado")

print("\n✅ Canonical URLs adicionadas!")
