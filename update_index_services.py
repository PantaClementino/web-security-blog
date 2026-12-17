with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Verificar se já tem link para services
if 'services.html' in content:
    print("services.html já está no index")
else:
    # Adicionar seção de serviços antes do CTA
    services_section = '''
    <div class="cta">
        <h2>Need Professional Security Services?</h2>
        <p>Get expert security assessment, pentesting, and code review for your applications</p>
        <a href="services.html" class="cta-button">View Services →</a>
    </div>

'''
    
    # Inserir antes do último CTA
    if '<div class="cta">' in content:
        # Encontrar o último CTA e inserir antes
        parts = content.rsplit('<div class="cta">', 1)
        if len(parts) == 2:
            content = parts[0] + services_section + '<div class="cta">' + parts[1]
            
            with open('index.html', 'w', encoding='utf-8') as f:
                f.write(content)
            print("✅ Seção de serviços adicionada ao index.html")
    else:
        print("❌ Não foi possível encontrar CTA")
