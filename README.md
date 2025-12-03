# Conversor de Gramática Regular BNF para AFD Mínimo

Implementação em Python de um conversor que transforma gramáticas regulares em formato BNF em autômatos finitos determinísticos (AFD) mínimos.

## 📋 Índice

- [Características](#características)
- [Requisitos](#requisitos)
- [Instalação](#instalação)
- [Uso Rápido](#uso-rápido)
- [Formato de Entrada](#formato-de-entrada)
- [Formato de Saída](#formato-de-saída)
- [Exemplos](#exemplos)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Algoritmos Utilizados](#algoritmos-utilizados)
- [Testes](#testes)
- [Desenvolvimento](#desenvolvimento)

## ✨ Características

- ✅ Parser de gramáticas BNF com suporte a epsilon (ε)
- ✅ Construção de AFN a partir de gramáticas regulares
- ✅ Determinização (AFN → AFD) usando construção de subconjuntos
- ✅ Minimização de AFD usando partição de estados equivalentes
- ✅ Remoção de estados inacessíveis e mortos
- ✅ Renomeação consistente de estados (S0, S1, S2, ...)
- ✅ Exportação em múltiplos formatos (CSV, DOT, tabela de transições)
- ✅ Simulação de strings no AFD com visualização passo-a-passo
- ✅ Interface de linha de comando (CLI) intuitiva
- ✅ Testes unitários com pytest
- ✅ Código bem documentado com docstrings

## 📦 Requisitos

### Obrigatórios

- **Python 3.10+** (desenvolvido e testado em Python 3.10)
- Bibliotecas padrão do Python (não requer instalação adicional)

### Opcionais

- **pytest** (para executar testes): `pip install pytest`
- **Graphviz** (para gerar imagens PNG dos autômatos): `sudo apt install graphviz`

## 🚀 Instalação

1. Clone ou baixe o repositório:
```bash
cd /home/linton69/Documentos/LFA
```

2. (Opcional) Crie um ambiente virtual:
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. (Opcional) Instale dependências de desenvolvimento:
```bash
pip install pytest
```

4. Verifique a instalação:
```bash
python3 main.py --help
```

## 💡 Uso Rápido

### Exemplo Básico

```bash
python3 main.py --input examples/vogais.txt --output output/vogais.csv
```

### Exemplo com Visualização

```bash
python3 main.py -i examples/vogais.txt -o output/vogais.csv -f csv \
    --dot output/vogais.dot --table output/vogais_table.csv --verbose
```

### Exemplo com Simulação

```bash
python3 main.py -i examples/vogais.txt -o output/vogais.csv --simulate "aeiou"
```

### Gerar Imagem PNG (requer Graphviz)

```bash
dot -Tpng output/vogais.dot -o output/vogais.png
```

## 📝 Formato de Entrada

As gramáticas devem estar em formato BNF:

```
<S> ::= a<A> | b<B>
<A> ::= a<A> | ε
<B> ::= b<B> | a
```

### Regras do Formato

- **Produções**: Use `::=` para separar lado esquerdo do direito
- **Não-terminais**: Envolva com `< >` (ex.: `<S>`, `<A>`)
- **Terminais**: Use símbolos literais (ex.: `a`, `b`, `0`, `1`)
- **Alternativas**: Separe com `|`
- **Epsilon**: Use `ε` ou linha vazia
- **Comentários**: Linhas começando com `#`

### Restrições

- A gramática deve ser **regular à direita**
- Formato válido: terminais seguidos de no máximo um não-terminal
- Exemplos válidos: `a`, `ab<S>`, `abc<T>`, `ε`
- Exemplos inválidos: `<S>a`, `<S><T>`, `a<S>b`

## 📤 Formato de Saída

### CSV (formato estruturado)

```csv
STATES
S0
S1

ALPHABET
a
b

INITIAL
S0

FINAL
S1

TRANSITIONS
Source,Symbol,Target
S0,a,S1
```

### DOT (Graphviz)

```dot
digraph "AFD Mínimo" {
    rankdir=LR;
    node [shape=circle];
    
    __start__ [shape=none, label=""];
    __start__ -> "S0";
    
    "S1" [shape=doublecircle];
    
    "S0" -> "S1" [label="a"];
}
```

### Tabela de Transições

```csv
State,a,b
S0 →,S1,-
S1 *,-,S0
```

Legenda:
- `→` = Estado inicial
- `*` = Estado final
- `-` = Sem transição

## 🎯 Exemplos

O projeto inclui 6 gramáticas de exemplo:

### 1. Vogais (`examples/vogais.txt`)
Reconhece palavras compostas apenas por vogais.
```
Exemplos válidos: a, aeiou, uuuu
Exemplos inválidos: abc, a1, (vazio)
```

### 2. Binário 01 (`examples/binario_01.txt`)
Reconhece strings binárias terminadas em '01'.
```
Exemplos válidos: 01, 101, 0001
Exemplos inválidos: 11, 10, 0
```

### 3. Par de A's (`examples/par_a.txt`)
Reconhece strings com número par de 'a's (incluindo zero).
```
Exemplos válidos: ε, aa, aaaa
Exemplos inválidos: a, aaa, aaaaa
```

### 4. Começa A Termina B (`examples/comeca_a_termina_b.txt`)
Reconhece strings que começam com 'a' e terminam com 'b'.
```
Exemplos válidos: ab, aab, abb
Exemplos inválidos: ba, a, b
```

### 5. Epsilon (`examples/epsilon.txt`)
Reconhece apenas a string vazia.

### 6. Identificador (`examples/identificador.txt`)
Reconhece identificadores simples (letra + letras/dígitos).

## 📂 Estrutura do Projeto

```
LFA/
├── main.py                 # CLI principal
├── demo.py                 # Script de demonstração (Python)
├── demo.sh                 # Script de demonstração (Bash)
├── README.md              # Este arquivo
├── RELATORIO.md           # Relatório técnico
├── APRESENTACAO.md        # Guia para apresentação em vídeo
├── requirements.txt       # Dependências (opcional)
├── src/                   # Código fonte
│   ├── __init__.py
│   ├── automaton.py       # Classe Automaton (AFN/AFD)
│   ├── parser_bnf.py      # Parser de gramáticas BNF
│   ├── grammar_to_afn.py  # Conversão Gramática → AFN
│   ├── determinization.py # Conversão AFN → AFD
│   ├── minimization.py    # Minimização de AFD
│   ├── cleanup.py         # Remoção de estados inúteis
│   └── export.py          # Exportação CSV/DOT
├── examples/              # Gramáticas de exemplo
│   ├── vogais.txt
│   ├── binario_01.txt
│   ├── par_a.txt
│   ├── comeca_a_termina_b.txt
│   ├── epsilon.txt
│   └── identificador.txt
├── tests/                 # Testes unitários
│   ├── __init__.py
│   ├── test_parser.py
│   ├── test_automaton.py
│   └── test_minimization.py
├── output/                # Arquivos de saída (gerados)
└── docs/                  # Documentação adicional
```

## 🔬 Algoritmos Utilizados

### 1. Construção de AFN
- **Algoritmo**: Conversão direta de gramática regular à direita
- **Complexidade**: O(p) onde p é o número de produções

### 2. Determinização (AFN → AFD)
- **Algoritmo**: Construção de subconjuntos (subset construction)
- **Complexidade**: O(2^n × |Σ|) no pior caso
  - n = número de estados do AFN
  - |Σ| = tamanho do alfabeto

### 3. Minimização
- **Algoritmo**: Partição de estados equivalentes (similar a Hopcroft)
- **Complexidade**: O(n² × |Σ|)
  - n = número de estados do AFD

### 4. Remoção de Estados Inúteis
- **Algoritmo**: BFS para estados alcançáveis e BFS reversa para estados vivos
- **Complexidade**: O(n + t)
  - n = número de estados
  - t = número de transições

## 🧪 Testes

### Executar Todos os Testes

```bash
pytest tests/ -v
```

### Executar Teste Específico

```bash
pytest tests/test_parser.py -v
pytest tests/test_automaton.py -v
pytest tests/test_minimization.py -v
```

### Cobertura de Testes

Os testes cobrem:
- ✅ Parsing de gramáticas (válidas e inválidas)
- ✅ Construção de AFN
- ✅ Determinização
- ✅ Minimização
- ✅ Remoção de estados inúteis
- ✅ Simulação de strings
- ✅ Pipeline completo (integração)

## 🎬 Demonstrações

### Executar Todas as Demonstrações (Python)

```bash
python3 demo.py
```

### Executar Todas as Demonstrações (Bash)

```bash
chmod +x demo.sh
./demo.sh
```

### Executar Demonstração Individual

```bash
python3 main.py -i examples/vogais.txt -o output/vogais.csv --verbose
```

## 🛠️ Desenvolvimento

### Opções do CLI

```
usage: main.py [-h] -i INPUT -o OUTPUT [-f {csv,dot,table}] [--table FILE]
               [--dot FILE] [--simulate STRING] [--verbose] [--no-cleanup]
               [--no-minimize] [--keep-names]

Opções:
  -i, --input INPUT          Arquivo de entrada (gramática BNF)
  -o, --output OUTPUT        Arquivo de saída (AFD mínimo)
  -f, --format {csv,dot,table}  Formato de saída (padrão: csv)
  --table FILE               Exportar tabela de transições
  --dot FILE                 Exportar arquivo DOT
  --simulate STRING          Simular AFD com string fornecida
  -v, --verbose              Mostrar informações detalhadas
  --no-cleanup               Não remover estados inúteis
  --no-minimize              Não aplicar minimização
  --keep-names               Manter nomes originais dos estados
```

### Adicionar Nova Gramática de Teste

1. Crie arquivo em `examples/nome.txt`
2. Siga o formato BNF descrito acima
3. Teste com: `python3 main.py -i examples/nome.txt -o output/nome.csv -v`

### Adicionar Novos Testes

1. Crie arquivo em `tests/test_nome.py`
2. Importe pytest e os módulos necessários
3. Defina classes de teste com métodos `test_*`
4. Execute com: `pytest tests/test_nome.py -v`

## 📊 Checklist de Requisitos

- [x] Leitura de gramática BNF
- [x] Construção de AFN
- [x] Determinização (AFN → AFD)
- [x] Minimização de AFD
- [x] Remoção de estados inacessíveis e mortos
- [x] Exportação CSV com todos os campos
- [x] Exportação DOT (Graphviz)
- [x] Exportação de tabela de transições
- [x] CLI funcional
- [x] Testes unitários
- [x] Ao menos 4 gramáticas de exemplo
- [x] Scripts de demonstração
- [x] README completo
- [x] Documentação de código (docstrings)
- [x] Simulação de strings no AFD
- [x] Renomeação de estados (S0, S1, ...)

## 📄 Licença

Este projeto foi desenvolvido como parte da disciplina de Linguagens Formais e Autômatos (LFA).

## 👥 Autores

Projeto desenvolvido para a disciplina de LFA.

## 📚 Referências

- Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.).
- Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.).
- Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2006). *Compilers: Principles, Techniques, and Tools* (2nd ed.).
