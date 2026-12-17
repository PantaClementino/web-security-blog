import re

# Ler index.html
with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Adicionar link para article7.html na seção de artigos
new_article = '''
        <article>
            <h2>Advanced Security Testing: From Zero to Hero (2024)</h2>
            <p><strong>Published:</strong> December 17, 2024 | <strong>Reading Time:</strong> 25 minutes</p>
            <p>Comprehensive guide covering advanced security testing techniques used by professional penetration testers and bug bounty hunters.</p>
            <h3>Key Topics</h3>
            <ul>
                <li>Advanced Authentication Attacks (OAuth, JWT)</li>
                <li>Business Logic Flaws (Race Conditions, IDOR)</li>
                <li>API Security (GraphQL, REST)</li>
                <li>Client-Side Attacks (DOM XSS, Prototype Pollution)</li>
                <li>Cloud Security (AWS, Azure)</li>
                <li>Mobile Security (Android, iOS)</li>
            </ul>
            <p><a href="article7.html">Read Full Article →</a></p>
        </article>
'''

# Inserir antes da seção de produtos
if 'article7.html' not in content:
    # Encontrar a seção de produtos
    products_section = content.find('<article>\n            <h2>Want More?')
    if products_section == -1:
        products_section = content.find('Want More?')
    
    if products_section != -1:
        # Inserir antes da seção "Want More"
        content = content[:products_section] + new_article + '\n        ' + content[products_section:]
        
        # Salvar
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(content)
        print("✓ Article 7 added to index.html")
    else:
        print("✗ Could not find insertion point")
else:
    print("✓ Article 7 already in index.html")
