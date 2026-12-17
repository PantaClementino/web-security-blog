#!/usr/bin/env python3
"""
Password Strength Analyzer & Generator
Ferramenta para analisar e gerar senhas seguras
"""

import random
import string
import re
import argparse
import math

class PasswordAnalyzer:
    def __init__(self):
        self.common_passwords = [
            'password', '123456', 'qwerty', 'admin', 'letmein',
            'welcome', 'monkey', 'dragon', 'master', 'login'
        ]
    
    def analyze_strength(self, password):
        """Analisa a força de uma senha"""
        score = 0
        feedback = []
        
        # Comprimento
        length = len(password)
        if length >= 8:
            score += 1
            feedback.append("✓ Comprimento mínimo (8+ caracteres)")
        if length >= 12:
            score += 1
            feedback.append("✓ Bom comprimento (12+ caracteres)")
        if length >= 16:
            score += 1
            feedback.append("✓ Excelente comprimento (16+ caracteres)")
        
        # Complexidade
        if re.search(r'[a-z]', password):
            score += 1
            feedback.append("✓ Contém letras minúsculas")
        if re.search(r'[A-Z]', password):
            score += 1
            feedback.append("✓ Contém letras maiúsculas")
        if re.search(r'\d', password):
            score += 1
            feedback.append("✓ Contém números")
        if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            score += 1
            feedback.append("✓ Contém caracteres especiais")
        
        # Penalidades
        if password.lower() in self.common_passwords:
            score -= 3
            feedback.append("✗ Senha muito comum")
        
        if re.search(r'(.)\1{2,}', password):
            score -= 1
            feedback.append("✗ Contém caracteres repetidos")
        
        if re.search(r'(123|abc|qwerty)', password.lower()):
            score -= 1
            feedback.append("✗ Contém sequências comuns")
        
        # Calcula entropia
        entropy = self.calculate_entropy(password)
        
        # Classificação
        if score >= 7:
            strength = "MUITO FORTE"
        elif score >= 5:
            strength = "FORTE"
        elif score >= 3:
            strength = "MÉDIA"
        else:
            strength = "FRACA"
        
        return {
            'score': score,
            'strength': strength,
            'entropy': entropy,
            'feedback': feedback
        }
    
    def calculate_entropy(self, password):
        """Calcula entropia da senha em bits"""
        charset_size = 0
        
        if re.search(r'[a-z]', password):
            charset_size += 26
        if re.search(r'[A-Z]', password):
            charset_size += 26
        if re.search(r'\d', password):
            charset_size += 10
        if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            charset_size += 32
        
        if charset_size == 0:
            return 0
        
        entropy = len(password) * math.log2(charset_size)
        return round(entropy, 2)
    
    def generate_password(self, length=16, use_upper=True, use_lower=True, 
                         use_digits=True, use_special=True):
        """Gera senha segura"""
        chars = ''
        
        if use_lower:
            chars += string.ascii_lowercase
        if use_upper:
            chars += string.ascii_uppercase
        if use_digits:
            chars += string.digits
        if use_special:
            chars += '!@#$%^&*()_+-=[]{}|;:,.<>?'
        
        if not chars:
            chars = string.ascii_letters + string.digits
        
        password = ''.join(random.choice(chars) for _ in range(length))
        return password

def main():
    parser = argparse.ArgumentParser(description='Password Analyzer & Generator')
    parser.add_argument('password', nargs='?', help='Password to analyze')
    parser.add_argument('-g', '--generate', action='store_true', help='Generate new password')
    parser.add_argument('-l', '--length', type=int, default=16, help='Password length (default: 16)')
    parser.add_argument('-n', '--number', type=int, default=1, help='Number of passwords to generate')
    
    args = parser.parse_args()
    
    analyzer = PasswordAnalyzer()
    
    if args.generate:
        print(f"\n=== Gerando {args.number} senha(s) ===\n")
        for i in range(args.number):
            password = analyzer.generate_password(args.length)
            analysis = analyzer.analyze_strength(password)
            print(f"Senha {i+1}: {password}")
            print(f"  Força: {analysis['strength']}")
            print(f"  Entropia: {analysis['entropy']} bits")
            print()
    elif args.password:
        print(f"\n=== Analisando senha ===\n")
        analysis = analyzer.analyze_strength(args.password)
        
        print(f"Força: {analysis['strength']}")
        print(f"Score: {analysis['score']}/8")
        print(f"Entropia: {analysis['entropy']} bits")
        print(f"\nFeedback:")
        for item in analysis['feedback']:
            print(f"  {item}")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
