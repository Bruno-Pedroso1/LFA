# Guia para Apresentação em Vídeo

## 📹 Visão Geral

Este documento fornece um roteiro detalhado para a apresentação do projeto em vídeo. Todos os membros da equipe devem participar da apresentação.

**Duração recomendada**: 15-20 minutos

## 🎯 Estrutura da Apresentação

### 1. Introdução (2-3 minutos)

#### 1.1 Apresentação da Equipe
- Apresentar cada membro da equipe
- Indicar nome e papel no projeto
- Mencionar principais contribuições individuais

**Exemplo de script**:
> "Olá, meu nome é [Nome] e fui responsável por [parte do projeto]. Neste vídeo, vou apresentar [módulo/funcionalidade específica]."

#### 1.2 Visão Geral do Projeto
- Explicar o objetivo: converter gramática BNF em AFD mínimo
- Mencionar aplicações práticas (compiladores, validação de padrões)
- Listar as principais funcionalidades implementadas

### 2. Uso de IA e Bibliotecas (2 minutos)

#### 2.1 Ferramentas de IA Utilizadas
- Listar quais IAs foram usadas (se houver)
- Explicar como foram utilizadas (geração de código, documentação, testes)
- Mostrar exemplos específicos

**Pontos importantes**:
- Ser transparente sobre o uso
- Mostrar que houve compreensão e adaptação do código gerado
- Destacar partes implementadas manualmente

#### 2.2 Bibliotecas Utilizadas
```
Bibliotecas Python:
- Padrão: re, csv, argparse, dataclasses
- Testes: pytest
- Opcional: graphviz (apenas para gerar imagens)
```

**Mencionar**:
- Preferência por bibliotecas padrão
- Justificar escolhas de dependências externas
- Nenhuma biblioteca "mágica" que faça o trabalho principal

### 3. Planejamento e Metodologia (2 minutos)

#### 3.1 Abordagem de Desenvolvimento
- Desenvolvimento modular (um módulo por vez)
- Testes contínuos durante implementação
- Documentação simultânea ao código

#### 3.2 Divisão do Trabalho
```
Exemplo de divisão:
- Membro 1: Parser BNF + Testes
- Membro 2: Construção AFN + Determinização
- Membro 3: Minimização + Cleanup
- Membro 4: Export + CLI + Documentação
```

**Mostrar**:
- Cronograma de desenvolvimento
- Principais desafios enfrentados
- Como foram resolvidos

### 4. Arquitetura do Sistema (3 minutos)

#### 4.1 Visão Geral dos Módulos

**Apresentar diagrama**:
```
Gramática BNF → Parser → AFN → Determinização → 
AFD → Cleanup → Minimização → Renomeação → Exportação
```

#### 4.2 Módulos Principais

**Para cada módulo, mencionar**:
- Responsabilidade
- Entrada e saída
- Algoritmo utilizado
- Complexidade

**Exemplo**:
> "O módulo de determinização implementa o algoritmo de construção de subconjuntos. Ele recebe um AFN e retorna um AFD equivalente. A complexidade é O(2^n × |Σ|) no pior caso, mas na prática é muito menor para gramáticas regulares típicas."

### 5. Estrutura do Projeto (2 minutos)

#### 5.1 Organização de Diretórios

**Mostrar na tela**:
```
LFA/
├── main.py              # Ponto de entrada
├── src/                 # Código fonte modular
├── tests/               # Testes unitários
├── examples/            # Gramáticas de exemplo
├── output/              # Arquivos gerados
└── docs/                # Documentação
```

#### 5.2 Principais Arquivos

**Destacar**:
- `main.py`: CLI principal
- `src/automaton.py`: Classe central
- `demo.py`: Script de demonstração
- `README.md`: Documentação completa

### 6. Explicação Detalhada do Código (6-8 minutos)

Este é o núcleo da apresentação. Cada membro deve apresentar parte do código.

#### 6.1 Leitura e Parsing (Membro 1)

**Mostrar**:
- Arquivo `src/parser_bnf.py`
- Função `parse_bnf_string`
- Regex para identificar produções
- Validação de gramática regular

**Demonstrar**:
```python
# Mostrar como o parser identifica produções
content = "<S> ::= a<A> | b"
grammar = parse_bnf_string(content)
print(grammar.productions)
```

**Pontos-chave**:
- Suporte a epsilon (ε)
- Tratamento de alternativas (|)
- Validação de formato

#### 6.2 Construção do AFN (Membro 1 ou 2)

**Mostrar**:
- Arquivo `src/grammar_to_afn.py`
- Função `grammar_to_nfa`
- Como produções viram transições

**Demonstrar**:
```python
# Exemplo: A → aB vira transição
# Estado A --a--> Estado B
```

**Explicar**:
- Estado inicial = símbolo inicial
- Estado final especial (FINAL)
- Produções com epsilon marcam estado como final

#### 6.3 Determinização (Membro 2)

**Mostrar**:
- Arquivo `src/determinization.py`
- Algoritmo de construção de subconjuntos
- Fecho epsilon

**Demonstrar**:
```python
# Mostrar como estados compostos são criados
# {S, A} vira um único estado no AFD
nfa = grammar_to_nfa(grammar)
dfa = nfa_to_dfa(nfa)
```

**Pontos-chave**:
- Estados compostos (conjuntos de estados do AFN)
- Processamento incremental (fila)
- Estados finais: qualquer conjunto contendo final do AFN

#### 6.4 Renomeação de Estados (Membro 2)

**Mostrar**:
- Função `rename_states`
- Convenção S0, S1, S2, ...

**Demonstrar**:
```python
# Antes: {S,A,FINAL}, {A,FINAL}, ...
# Depois: S0, S1, S2, ...
renamed = rename_states(dfa, prefix="S")
```

#### 6.5 Verificação de Estados Alcançáveis e Vivos (Membro 3)

**Mostrar**:
- Arquivo `src/cleanup.py`
- Funções `_find_reachable_states` e `_find_alive_states`
- Algoritmos BFS

**Demonstrar**:
```python
# BFS a partir do estado inicial
reachable = _find_reachable_states(dfa)

# BFS reversa a partir de estados finais
alive = _find_alive_states(dfa)
```

**Explicar**:
- Estados inacessíveis: não alcançados do inicial
- Estados mortos: não alcançam nenhum final
- Remoção melhora eficiência da minimização

#### 6.6 Minimização (Membro 3)

**Mostrar**:
- Arquivo `src/minimization.py`
- Função `minimize_dfa`
- Algoritmo de partição

**Demonstrar**:
```python
# Partição inicial: finais vs não-finais
# Refinamento: dividir partições
minimized = minimize_dfa(dfa)
```

**Pontos-chave**:
- Conceito de estados equivalentes
- Assinaturas de transições
- Convergência do algoritmo

#### 6.7 Exportação e Visualização (Membro 4)

**Mostrar**:
- Arquivo `src/export.py`
- Funções `export_to_csv`, `export_to_dot`
- Formato dos arquivos gerados

**Demonstrar**:
```python
# Exportar em múltiplos formatos
export_to_csv(minimized, "output.csv")
export_to_dot(minimized, "output.dot")
```

### 7. Demonstrações Práticas (3-4 minutos)

Executar exemplos reais mostrando o terminal.

#### 7.1 Demonstração com AFD Simples

**Exemplo: Vogais**

```bash
# Terminal
python3 main.py -i examples/vogais.txt -o output/vogais.csv --verbose
```

**Mostrar**:
- Output detalhado de cada passo
- Arquivos gerados (CSV, DOT)
- Visualizar arquivo CSV no editor

**Testar strings**:
```bash
python3 main.py -i examples/vogais.txt -o output/vogais.csv --simulate "aeiou"
# Resultado: ACEITA ✓

python3 main.py -i examples/vogais.txt -o output/vogais.csv --simulate "abc"
# Resultado: REJEITA ✗
```

#### 7.2 Demonstração com AFN Complexo

**Exemplo: Binário terminando em 01**

```bash
python3 main.py -i examples/binario_01.txt -o output/binario_01.csv --verbose
```

**Destacar**:
- Estados compostos durante determinização
- Redução após minimização
- Remoção de estados mortos

#### 7.3 Demonstração de Visualização

**Gerar imagem**:
```bash
dot -Tpng output/vogais.dot -o output/vogais.png
```

**Mostrar**:
- Imagem do autômato
- Explicar elementos visuais (setas, círculos duplos)
- Validar visualmente a correção

#### 7.4 Executar Demo Completo

```bash
python3 demo.py
# ou
./demo.sh
```

**Mostrar**:
- Múltiplos exemplos sendo processados
- Arquivos gerados no diretório output/
- Estatísticas de redução de estados

### 8. Testes e Validação (2 minutos)

#### 8.1 Executar Testes Unitários

```bash
pytest tests/ -v
```

**Mostrar**:
- Testes passando
- Cobertura de diferentes cenários
- Exemplos de asserções

#### 8.2 Casos de Teste Importantes

**Mencionar**:
- Parser com gramáticas válidas e inválidas
- Construção de AFN com epsilon
- Determinização preserva linguagem
- Minimização reduz estados equivalentes
- Pipeline completo (integração)

### 9. Conclusão (1-2 minutos)

#### 9.1 Resumo de Conquistas

**Listar**:
- ✅ Todos os requisitos funcionais atendidos
- ✅ Código modular e bem documentado
- ✅ Testes abrangentes
- ✅ Interface CLI intuitiva
- ✅ Múltiplos formatos de exportação

#### 9.2 Aprendizados

**Compartilhar**:
- Desafios técnicos superados
- Conceitos de autômatos consolidados
- Importância de testes e documentação
- Trabalho em equipe

#### 9.3 Trabalhos Futuros

**Sugerir melhorias**:
- Interface gráfica (GUI)
- Suporte a expressões regulares
- Otimizações para gramáticas grandes
- Visualização interativa do processo

## 🎬 Dicas de Apresentação

### Preparação

1. **Ensaiar**: Praticar várias vezes antes de gravar
2. **Timing**: Cronometrar cada seção
3. **Backup**: Ter exemplos prontos em caso de problemas
4. **Terminal limpo**: Fonte grande e legível

### Durante a Gravação

1. **Falar claramente**: Articular bem as palavras
2. **Mostrar código**: Zoom quando necessário
3. **Explicar, não apenas ler**: Demonstrar compreensão
4. **Interagir**: Fazer perguntas retóricas, conectar conceitos

### Aspectos Técnicos

1. **Áudio**: Microfone de qualidade, sem ruído de fundo
2. **Vídeo**: Resolução mínima 720p, preferencialmente 1080p
3. **Tela**: Compartilhar tela com terminal visível
4. **Edição**: Cortar pausas longas, adicionar legendas se possível

### Distribuição do Tempo

```
Seção                          Tempo    Responsável
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Introdução                  2-3 min  Todos
2. IA e Bibliotecas           2 min    Membro 1
3. Planejamento               2 min    Membro 1
4. Arquitetura                3 min    Membro 2
5. Estrutura do Projeto       2 min    Membro 2
6. Código - Parsing           1.5 min  Membro 1
6. Código - AFN               1 min    Membro 1
6. Código - Determinização    1.5 min  Membro 2
6. Código - Renomeação        1 min    Membro 2
6. Código - Cleanup           1.5 min  Membro 3
6. Código - Minimização       1.5 min  Membro 3
6. Código - Exportação        1 min    Membro 4
7. Demonstrações              3-4 min  Membro 4
8. Testes                     2 min    Membro 3
9. Conclusão                  2 min    Todos
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TOTAL                         15-20 min
```

## 📋 Checklist Pré-Gravação

- [ ] Todos os membros ensaiaram suas partes
- [ ] Exemplos funcionando corretamente
- [ ] Terminal configurado (fonte grande, cores)
- [ ] Arquivos de saída limpos (deletar output/* antes)
- [ ] Testes passando (executar pytest antes)
- [ ] Ambiente virtual ativado (se usado)
- [ ] Graphviz instalado (para demo de imagens)
- [ ] Microfone testado
- [ ] Software de gravação testado
- [ ] Roteiro impresso ou em segunda tela

## 🎥 Estrutura Sugerida de Edição

### Transições entre Membros

Use slides ou texto na tela:
```
[Transição]
═════════════════════════════
  MÓDULO: Minimização de AFD
  Apresentado por: [Nome]
═════════════════════════════
```

### Destaque de Código

Ao mostrar código importante:
- Zoom no trecho relevante
- Highlight da linha atual
- Comentário em voz explicando lógica

### Demonstrações

Split screen:
- Metade: terminal com comandos
- Metade: câmera do apresentador (opcional)

## 📊 Métricas para Mencionar

Durante a apresentação, destacar:

```
Estatísticas do Projeto:
- Linhas de código: ~2500
- Módulos: 7
- Funções: ~50
- Testes: 28
- Exemplos: 6
- Cobertura de testes: Abrangente
```

## ✅ Checklist Final

Antes de submeter o vídeo:

- [ ] Todos os membros aparecem e participam
- [ ] Uso de IA mencionado (se aplicável)
- [ ] Arquitetura explicada claramente
- [ ] Código principal demonstrado
- [ ] Todos os passos do pipeline mostrados
- [ ] Demonstrações práticas executadas
- [ ] Testes mostrados rodando
- [ ] Áudio e vídeo com boa qualidade
- [ ] Duração dentro do esperado (15-20 min)
- [ ] Conclusão clara e profissional

---

**Boa sorte com a apresentação! 🚀**
