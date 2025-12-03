# 📁 Estrutura do Projeto LFA

```
LFA/
│
├── 📄 main.py                      # CLI principal do conversor
├── 🎬 demo.py                      # Script de demonstração (Python)
├── 🎬 demo.sh                      # Script de demonstração (Bash)
│
├── 📚 README.md                    # Documentação principal completa
├── 🚀 QUICKSTART.md                # Guia de início rápido
├── 📦 ENTREGA.md                   # Instruções de entrega
├── 📊 SUMARIO.md                   # Sumário executivo do projeto
│
├── 📋 requirements.txt             # Dependências Python (opcional)
├── 🔒 .gitignore                   # Configuração Git
│
├── 📂 src/                         # Código fonte modular
│   ├── __init__.py                 # Inicialização do pacote
│   ├── automaton.py                # Classe Automaton (AFN/AFD)
│   ├── parser_bnf.py               # Parser de gramáticas BNF
│   ├── grammar_to_afn.py           # Conversão Gramática → AFN
│   ├── determinization.py          # Determinização AFN → AFD
│   ├── minimization.py             # Minimização de AFD
│   ├── cleanup.py                  # Remoção de estados inúteis
│   └── export.py                   # Exportação CSV/DOT/Tabela
│
├── 📂 tests/                       # Testes unitários
│   ├── __init__.py                 # Inicialização do pacote
│   ├── test_parser.py              # Testes do parser BNF
│   ├── test_automaton.py           # Testes de AFN/AFD
│   └── test_minimization.py        # Testes de minimização
│
├── 📂 examples/                    # Gramáticas de exemplo
│   ├── vogais.txt                  # Palavras com vogais
│   ├── binario_01.txt              # Binário terminando em 01
│   ├── par_a.txt                   # Número par de 'a's
│   ├── comeca_a_termina_b.txt      # Começa 'a', termina 'b'
│   ├── epsilon.txt                 # String vazia
│   └── identificador.txt           # Identificador simples
│
├── 📂 docs/                        # Documentação adicional
│   ├── RELATORIO.md                # Relatório técnico detalhado
│   └── APRESENTACAO.md             # Guia para apresentação em vídeo
│
└── 📂 output/                      # Arquivos de saída (gerados)
    ├── .gitkeep                    # Manter diretório no Git
    ├── vogais.csv                  # AFD mínimo em CSV
    ├── vogais.dot                  # AFD mínimo em DOT
    ├── vogais_table.csv            # Tabela de transições
    └── vogais.png                  # Imagem do autômato (se Graphviz instalado)
```

## 📋 Descrição dos Arquivos

### Arquivos Principais

#### `main.py`
Script principal com CLI completa usando argparse.
- Interface de linha de comando
- Pipeline completo de conversão
- Múltiplas opções de exportação
- Simulação de strings

#### `demo.py` e `demo.sh`
Scripts de demonstração automática.
- Executam múltiplos exemplos
- Geram arquivos de saída
- Testam simulações
- Mostram estatísticas

### Módulo `src/`

#### `automaton.py` (200 linhas)
Representação de autômatos finitos.
- Classe `Automaton`
- Suporte a AFN e AFD
- Fecho epsilon
- Simulação de strings
- Métodos: `add_state`, `add_transition`, `simulate`, `epsilon_closure`

#### `parser_bnf.py` (224 linhas)
Parser de gramáticas BNF.
- Classe `Grammar`
- Parsing com regex
- Validação de formato
- Extração de símbolos
- Funções: `parse_bnf_file`, `parse_bnf_string`, `validate_regular_grammar`

#### `grammar_to_afn.py` (150 linhas)
Construção de AFN a partir de gramática.
- Conversão direta
- Tratamento de epsilon
- Estados intermediários
- Função: `grammar_to_nfa`

#### `determinization.py` (200 linhas)
Determinização e renomeação.
- Construção de subconjuntos
- Estados compostos
- Renomeação (S0, S1, ...)
- Funções: `nfa_to_dfa`, `rename_states`

#### `minimization.py` (180 linhas)
Minimização de AFD.
- Partição de estados
- Estados equivalentes
- Algoritmo iterativo
- Função: `minimize_dfa`

#### `cleanup.py` (160 linhas)
Remoção de estados inúteis.
- Estados inacessíveis (BFS)
- Estados mortos (BFS reversa)
- Funções: `remove_unreachable_states`, `remove_dead_states`, `remove_useless_states`

#### `export.py` (150 linhas)
Exportação em múltiplos formatos.
- Formato CSV estruturado
- Formato DOT (Graphviz)
- Tabela de transições
- Funções: `export_to_csv`, `export_to_dot`, `export_transition_table`

### Módulo `tests/`

#### `test_parser.py` (120 linhas)
Testes do parser BNF.
- Parsing válido e inválido
- Epsilon e alternativas
- Validação de gramática regular
- 10 testes

#### `test_automaton.py` (140 linhas)
Testes de construção e determinização.
- Construção de AFN
- Determinização AFN → AFD
- Simulação de strings
- Renomeação de estados
- 8 testes

#### `test_minimization.py` (240 linhas)
Testes de minimização e integração.
- Minimização correta
- Remoção de estados inúteis
- Pipeline completo
- Preservação de linguagem
- 10 testes

### Exemplos em `examples/`

#### `vogais.txt`
Gramática que reconhece palavras com vogais.
```
<S> ::= a<A> | e<A> | i<A> | o<A> | u<A>
<A> ::= a<A> | e<A> | i<A> | o<A> | u<A> | ε
```
Válidas: `a`, `aeiou`, `uuuu`
Inválidas: `abc`, `a1`

#### `binario_01.txt`
Strings binárias terminadas em '01'.
```
<S> ::= 0<S> | 1<S> | 0<A>
<A> ::= 1
```
Válidas: `01`, `101`, `0001`
Inválidas: `11`, `10`, `0`

#### `par_a.txt`
Número par de 'a's (incluindo zero).
```
<S> ::= a<A> | ε
<A> ::= a<S>
```
Válidas: ``, `aa`, `aaaa`
Inválidas: `a`, `aaa`

#### `comeca_a_termina_b.txt`
Começa com 'a' e termina com 'b'.
```
<S> ::= a<A>
<A> ::= a<A> | b<B>
<B> ::= a<A> | b<B> | ε
```
Válidas: `ab`, `aab`, `abb`
Inválidas: `ba`, `a`, `b`

#### `epsilon.txt`
Apenas string vazia.
```
<S> ::= ε
```
Válidas: ``
Inválidas: `a`, qualquer outra

#### `identificador.txt`
Identificador simples (letra + letras/dígitos).
```
<S> ::= a<A> | b<A> | ... | z<A>
<A> ::= a<A> | ... | z<A> | 0<A> | ... | 9<A> | ε
```
Válidas: `a`, `abc`, `a1`, `abc123`
Inválidas: `1a`, `@abc`

### Documentação em `docs/`

#### `RELATORIO.md` (500 linhas)
Relatório técnico completo.
- Introdução e objetivos
- Arquitetura detalhada
- Algoritmos implementados
- Decisões de design
- Dificuldades e soluções
- Resultados e conclusões

#### `APRESENTACAO.md` (450 linhas)
Guia completo para apresentação em vídeo.
- Estrutura de 15-20 minutos
- Roteiro detalhado por seção
- Distribuição entre membros
- Checklist de preparação
- Dicas de gravação

### Documentação Raiz

#### `README.md` (450 linhas)
Documentação principal do projeto.
- Instalação e uso
- Formato de entrada/saída
- Exemplos práticos
- Algoritmos e complexidades
- Testes e desenvolvimento

#### `QUICKSTART.md` (200 linhas)
Guia de início rápido.
- Comandos essenciais
- Exemplos rápidos
- Solução de problemas
- Checklist de verificação

#### `ENTREGA.md` (300 linhas)
Instruções de entrega.
- Checklist de entregáveis
- Formato de entrega
- Validação pré-entrega
- Critérios de aceitação
- Preparação do vídeo

#### `SUMARIO.md` (250 linhas)
Sumário executivo.
- Status do projeto
- Estatísticas
- Funcionalidades
- Checklist final

## 📊 Estatísticas por Diretório

```
Diretório       Arquivos    Linhas    Descrição
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
src/            8           ~1514     Código fonte principal
tests/          4           ~500      Testes unitários
examples/       6           ~150      Gramáticas de exemplo
docs/           2           ~950      Documentação técnica
raiz/           6           ~1350     Documentação geral
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TOTAL           26          ~4464     Linhas totais
```

## 🎯 Arquivos por Categoria

### Código Python (.py)
- `main.py`
- `demo.py`
- `src/*.py` (8 arquivos)
- `tests/*.py` (4 arquivos)
**Total**: 14 arquivos Python

### Documentação (.md)
- `README.md`
- `QUICKSTART.md`
- `ENTREGA.md`
- `SUMARIO.md`
- `docs/RELATORIO.md`
- `docs/APRESENTACAO.md`
**Total**: 6 arquivos Markdown

### Gramáticas (.txt)
- `examples/*.txt` (6 arquivos)
**Total**: 6 arquivos de gramática

### Scripts (.sh)
- `demo.sh`
**Total**: 1 script Bash

### Configuração
- `requirements.txt`
- `.gitignore`
- `output/.gitkeep`
**Total**: 3 arquivos de configuração

## 📦 Total de Arquivos

**Arquivos principais**: 28
**Diretórios**: 5 (src, tests, examples, docs, output)
**Linhas de código**: ~2200
**Linhas de documentação**: ~1600
**Linhas totais**: ~4500

## ✨ Conclusão

Projeto completo e bem estruturado com:
- ✅ Código modular e testado
- ✅ Documentação abrangente
- ✅ Exemplos diversos
- ✅ Scripts de demonstração
- ✅ Testes automatizados

**Pronto para entrega e apresentação!** 🚀
