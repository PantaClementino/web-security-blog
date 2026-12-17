import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Verificar se já tem article6
if 'article6.html' in content:
    print("article6 já está no index")
else:
    # Adicionar link para article6 na seção de artigos
    new_article = '''
        <div class="article-card">
            <h3><a href="article6.html">API Security Testing: Complete Guide</a></h3>
            <p>Master API security testing with practical examples. Learn to find BOLA, mass assignment, SSRF, and GraphQL vulnerabilities.</p>
            <a href="article6.html" class="read-more">Read Article →</a>
        </div>
'''
    
    # Inserir antes do último </div> da seção de artigos
    # Procurar pelo padrão de outros artigos
    if 'article5.html' in content:
        # Adicionar após article5
        content = content.replace(
            '</div>\n\n        <div class="cta">',
            new_article + '\n    </div>\n\n    <div class="cta">'
        )
        
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(content)
        print("✅ article6 adicionado ao index.html")
    else:
        print("❌ Não foi possível encontrar onde inserir article6")
