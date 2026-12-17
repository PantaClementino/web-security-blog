# Ler products.html
with open('products.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Encontrar a última tag de fechamento de produto antes do bundle
insert_index = -1
for i, line in enumerate(lines):
    if '</div>' in line and i > 0:
        # Verificar se é um produto
        for j in range(max(0, i-10), i):
            if 'class="product"' in lines[j]:
                insert_index = i + 1
                break

if insert_index != -1:
    # Inserir novos produtos
    new_products = '''
        <div class="product">
            <h3>Complete Penetration Testing Course (2024 Edition)</h3>
            <p class="price">€299 <span class="old-price">€399</span></p>
            <p>Comprehensive course covering everything you need to become a professional penetration tester.</p>
            <ul>
                <li>8 comprehensive modules (400+ pages)</li>
                <li>From reconnaissance to post-exploitation</li>
                <li>Web, network, and wireless attacks</li>
                <li>Privilege escalation techniques</li>
                <li>Reporting and documentation</li>
                <li>Career development guide</li>
            </ul>
            <a href="mailto:gilmend97@gmail.com?subject=Penetration%20Testing%20Course%20Purchase" class="buy-btn">Purchase Now</a>
        </div>

        <div class="product">
            <h3>API Security Testing Masterclass</h3>
            <p class="price">€149 <span class="old-price">€199</span></p>
            <p>Complete guide to API security testing with practical examples and automation scripts.</p>
            <ul>
                <li>6 comprehensive modules (100+ pages)</li>
                <li>Authentication & Authorization testing</li>
                <li>Input validation & injection attacks</li>
                <li>Business logic flaws</li>
                <li>50+ automation scripts included</li>
                <li>Professional report templates</li>
            </ul>
            <a href="mailto:gilmend97@gmail.com?subject=API%20Security%20Masterclass%20Purchase" class="buy-btn">Purchase Now</a>
        </div>
'''
    lines.insert(insert_index, new_products)
    
    # Salvar
    with open('products.html', 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print("✓ New products added to products.html")
else:
    print("✗ Could not find insertion point")
