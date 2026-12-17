# Ler index.html
with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Encontrar a última tag de fechamento de artigo
insert_index = -1
for i, line in enumerate(lines):
    if '</article>' in line:
        insert_index = i + 1

if insert_index != -1:
    # Inserir novo artigo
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
    lines.insert(insert_index, new_article)
    
    # Salvar
    with open('index.html', 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print("✓ Article 7 added to index.html")
else:
    print("✗ Could not find insertion point")
