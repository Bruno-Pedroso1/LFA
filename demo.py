#!/usr/bin/env python3
"""
Script de demonstração do conversor de Gramática BNF para AFD Mínimo.

Este script executa vários exemplos de conversão e gera os arquivos de saída.
"""

import os
import sys
import subprocess

# Diretório base do projeto
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
EXAMPLES_DIR = os.path.join(BASE_DIR, "examples")

# Garantir que o diretório de saída existe
os.makedirs(OUTPUT_DIR, exist_ok=True)


def run_example(name, input_file, test_strings=None):
    """
    Executa um exemplo de conversão.
    
    Args:
        name: Nome do exemplo
        input_file: Arquivo de entrada com a gramática
        test_strings: Lista de strings para simular (opcional)
    """
    print("=" * 80)
    print(f"EXEMPLO: {name}")
    print("=" * 80)
    
    output_csv = os.path.join(OUTPUT_DIR, f"{name}.csv")
    output_dot = os.path.join(OUTPUT_DIR, f"{name}.dot")
    output_table = os.path.join(OUTPUT_DIR, f"{name}_table.csv")
    
    # Executar conversão com verbose
    cmd = [
        sys.executable,
        "main.py",
        "--input", input_file,
        "--output", output_csv,
        "--format", "csv",
        "--dot", output_dot,
        "--table", output_table,
        "--verbose"
    ]
    
    print(f"\nComando: {' '.join(cmd)}\n")
    result = subprocess.run(cmd, capture_output=False)
    
    if result.returncode != 0:
        print(f"ERRO ao executar exemplo {name}")
        return
    
    # Testar strings se fornecidas
    if test_strings:
        print("\n" + "-" * 80)
        print("TESTES DE SIMULAÇÃO")
        print("-" * 80)
        
        for test_string in test_strings:
            cmd_sim = [
                sys.executable,
                "main.py",
                "--input", input_file,
                "--output", output_csv,
                "--simulate", test_string
            ]
            
            print(f"\nTestando string: '{test_string}'")
            subprocess.run(cmd_sim, capture_output=False)
    
    # Tentar gerar PNG se Graphviz estiver disponível
    try:
        output_png = os.path.join(OUTPUT_DIR, f"{name}.png")
        subprocess.run(
            ["dot", "-Tpng", output_dot, "-o", output_png],
            check=True,
            capture_output=True
        )
        print(f"\n✓ Imagem PNG gerada: {output_png}")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("\n⚠ Graphviz não encontrado. Imagem PNG não foi gerada.")
        print("  Instale com: sudo apt install graphviz")
    
    print("\n")


def main():
    """Executa todas as demonstrações."""
    print("\n")
    print("*" * 80)
    print("DEMONSTRAÇÕES DO CONVERSOR BNF → AFD MÍNIMO")
    print("*" * 80)
    print("\n")
    
    # Exemplo 1: Vogais
    run_example(
        name="vogais",
        input_file=os.path.join(EXAMPLES_DIR, "vogais.txt"),
        test_strings=["a", "aeiou", "abc", ""]
    )
    
    # Exemplo 2: Binário terminando em 01
    run_example(
        name="binario_01",
        input_file=os.path.join(EXAMPLES_DIR, "binario_01.txt"),
        test_strings=["01", "001", "101", "11", ""]
    )
    
    # Exemplo 3: Número par de 'a's
    run_example(
        name="par_a",
        input_file=os.path.join(EXAMPLES_DIR, "par_a.txt"),
        test_strings=["", "aa", "aaaa", "a", "aaa"]
    )
    
    # Exemplo 4: Começa com 'a' e termina com 'b'
    run_example(
        name="comeca_a_termina_b",
        input_file=os.path.join(EXAMPLES_DIR, "comeca_a_termina_b.txt"),
        test_strings=["ab", "aab", "abb", "a", "b", "ba"]
    )
    
    # Exemplo 5: Epsilon
    run_example(
        name="epsilon",
        input_file=os.path.join(EXAMPLES_DIR, "epsilon.txt"),
        test_strings=["", "a"]
    )
    
    print("*" * 80)
    print("DEMONSTRAÇÕES CONCLUÍDAS")
    print("*" * 80)
    print(f"\nArquivos de saída gerados em: {OUTPUT_DIR}")
    print("\nArquivos gerados:")
    print("  - *.csv: Autômato em formato CSV")
    print("  - *_table.csv: Tabela de transições")
    print("  - *.dot: Arquivo Graphviz DOT")
    print("  - *.png: Imagem do autômato (se Graphviz instalado)")
    print("\n")


if __name__ == "__main__":
    main()
