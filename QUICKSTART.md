# 🚀 Quick Start Guide

## Instalação e Execução Rápida

### 1. Verificar Requisitos
```bash
python3 --version  # Deve ser 3.10+
```

### 2. Executar Exemplo Rápido
```bash
cd /home/linton69/Documentos/LFA
python3 main.py -i examples/vogais.txt -o output/teste.csv --verbose
```

### 3. Testar Simulação
```bash
python3 main.py -i examples/vogais.txt -o output/teste.csv --simulate "aeiou"
```

### 4. Executar Todas as Demonstrações
```bash
python3 demo.py
# ou
./demo.sh
```

### 5. Executar Testes
```bash
# Instalar pytest (se necessário)
pip install pytest

# Rodar testes
pytest tests/ -v
```

## 📝 Comandos Essenciais

### Conversão Básica
```bash
python3 main.py -i <arquivo_entrada.txt> -o <arquivo_saida.csv>
```

### Conversão com Todos os Formatos
```bash
python3 main.py -i examples/vogais.txt \
    -o output/vogais.csv \
    --dot output/vogais.dot \
    --table output/vogais_table.csv \
    --verbose
```

### Gerar Imagem PNG (requer Graphviz)
```bash
# Instalar Graphviz
sudo apt install graphviz  # Ubuntu/Debian
brew install graphviz      # macOS

# Gerar imagem
dot -Tpng output/vogais.dot -o output/vogais.png
```

### Simular String
```bash
python3 main.py -i examples/vogais.txt -o output/vogais.csv --simulate "aeiou"
```

## 📂 Exemplos Disponíveis

| Arquivo | Descrição | Teste |
|---------|-----------|-------|
| `vogais.txt` | Palavras com vogais | `aeiou` ✓, `abc` ✗ |
| `binario_01.txt` | Binário terminando em 01 | `101` ✓, `10` ✗ |
| `par_a.txt` | Número par de 'a's | `aa` ✓, `aaa` ✗ |
| `comeca_a_termina_b.txt` | Começa 'a', termina 'b' | `ab` ✓, `ba` ✗ |
| `epsilon.txt` | Apenas string vazia | `` ✓, `a` ✗ |
| `identificador.txt` | Identificador simples | `abc123` ✓ |

## 🧪 Testes Rápidos

```bash
# Teste 1: Vogais
python3 main.py -i examples/vogais.txt -o output/vogais.csv --simulate "aeiou"
# Esperado: ACEITA ✓

# Teste 2: Vogais (inválido)
python3 main.py -i examples/vogais.txt -o output/vogais.csv --simulate "abc"
# Esperado: REJEITA ✗

# Teste 3: Par de A's
python3 main.py -i examples/par_a.txt -o output/par_a.csv --simulate "aa"
# Esperado: ACEITA ✓

# Teste 4: Par de A's (ímpar)
python3 main.py -i examples/par_a.txt -o output/par_a.csv --simulate "aaa"
# Esperado: REJEITA ✗
```

## 📊 Estrutura de Arquivos de Saída

### CSV (arquivo.csv)
```csv
STATES
S0
S1

ALPHABET
a

INITIAL
S0

FINAL
S1

TRANSITIONS
Source,Symbol,Target
S0,a,S1
```

### DOT (arquivo.dot)
```dot
digraph "AFD Mínimo" {
    rankdir=LR;
    __start__ -> "S0";
    "S1" [shape=doublecircle];
    "S0" -> "S1" [label="a"];
}
```

### Tabela (arquivo_table.csv)
```csv
State,a,b
S0 →,S1,-
S1 *,-,S0
```

## 🐛 Solução de Problemas

### Erro: "ModuleNotFoundError"
```bash
# Certifique-se de estar no diretório correto
cd /home/linton69/Documentos/LFA
python3 main.py --help
```

### Erro: "pytest not found"
```bash
# Instalar pytest
pip install pytest
# ou
pip3 install pytest
```

### Erro: "dot: command not found"
```bash
# Instalar Graphviz
sudo apt install graphviz  # Ubuntu/Debian
```

### Erro: "Permission denied: demo.sh"
```bash
chmod +x demo.sh
./demo.sh
```

## 📖 Documentação Completa

- **README.md**: Documentação completa do projeto
- **docs/RELATORIO.md**: Relatório técnico detalhado
- **docs/APRESENTACAO.md**: Guia para apresentação em vídeo

## ✅ Checklist de Verificação

- [ ] Python 3.10+ instalado
- [ ] Todos os arquivos em `src/` presentes
- [ ] Exemplos em `examples/` disponíveis
- [ ] Executar `python3 main.py --help` funciona
- [ ] Executar `python3 demo.py` funciona
- [ ] (Opcional) pytest instalado e testes passando
- [ ] (Opcional) Graphviz instalado para gerar imagens

## 🎯 Próximos Passos

1. ✅ Execute um exemplo básico
2. ✅ Explore os arquivos de saída
3. ✅ Teste com suas próprias gramáticas
4. ✅ Execute os testes unitários
5. ✅ Leia a documentação completa

---

**Dúvidas?** Consulte o README.md completo ou os arquivos em docs/
