#!/bin/bash
# Script de demonstração do conversor BNF → AFD Mínimo

echo "=========================================="
echo "DEMONSTRAÇÕES DO CONVERSOR BNF → AFD MÍNIMO"
echo "=========================================="
echo ""

# Criar diretório de saída
mkdir -p output

# Exemplo 1: Vogais
echo "=========================================="
echo "EXEMPLO 1: Gramática de vogais"
echo "=========================================="
python3 main.py -i examples/vogais.txt -o output/vogais.csv -f csv --dot output/vogais.dot --table output/vogais_table.csv --verbose
echo ""
echo "Testando strings:"
python3 main.py -i examples/vogais.txt -o output/vogais.csv --simulate "aeiou"
python3 main.py -i examples/vogais.txt -o output/vogais.csv --simulate "abc"
echo ""

# Exemplo 2: Binário terminando em 01
echo "=========================================="
echo "EXEMPLO 2: Binário terminando em 01"
echo "=========================================="
python3 main.py -i examples/binario_01.txt -o output/binario_01.csv -f csv --dot output/binario_01.dot --table output/binario_01_table.csv --verbose
echo ""
echo "Testando strings:"
python3 main.py -i examples/binario_01.txt -o output/binario_01.csv --simulate "01"
python3 main.py -i examples/binario_01.txt -o output/binario_01.csv --simulate "101"
echo ""

# Exemplo 3: Número par de 'a's
echo "=========================================="
echo "EXEMPLO 3: Número par de 'a's"
echo "=========================================="
python3 main.py -i examples/par_a.txt -o output/par_a.csv -f csv --dot output/par_a.dot --table output/par_a_table.csv --verbose
echo ""
echo "Testando strings:"
python3 main.py -i examples/par_a.txt -o output/par_a.csv --simulate ""
python3 main.py -i examples/par_a.txt -o output/par_a.csv --simulate "aa"
python3 main.py -i examples/par_a.txt -o output/par_a.csv --simulate "aaa"
echo ""

# Gerar imagens PNG se Graphviz estiver instalado
if command -v dot &> /dev/null; then
    echo "=========================================="
    echo "GERANDO IMAGENS PNG"
    echo "=========================================="
    dot -Tpng output/vogais.dot -o output/vogais.png
    dot -Tpng output/binario_01.dot -o output/binario_01.png
    dot -Tpng output/par_a.dot -o output/par_a.png
    echo "✓ Imagens PNG geradas com sucesso!"
    echo ""
else
    echo "⚠ Graphviz não encontrado. Imagens PNG não foram geradas."
    echo "  Instale com: sudo apt install graphviz"
    echo ""
fi

echo "=========================================="
echo "DEMONSTRAÇÕES CONCLUÍDAS"
echo "=========================================="
echo "Arquivos gerados no diretório: output/"
echo ""
