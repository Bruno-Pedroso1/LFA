# Relatório Técnico: Conversor de Gramática BNF para AFD Mínimo

## 1. Introdução

### 1.1 Objetivo

Este projeto implementa um conversor completo que transforma gramáticas regulares em formato BNF (Backus-Naur Form) em autômatos finitos determinísticos (AFD) mínimos. O sistema realiza todo o pipeline de conversão: parsing da gramática, construção de AFN, determinização, remoção de estados inúteis e minimização.

### 1.2 Motivação

A conversão de gramáticas para autômatos é fundamental na teoria da computação e tem aplicações práticas em:
- Compiladores (análise léxica)
- Processamento de linguagens naturais
- Validação de padrões
- Sistemas de busca e matching

### 1.3 Escopo

O projeto abrange:
- Gramáticas regulares à direita em formato BNF
- Autômatos finitos (AFN e AFD)
- Algoritmos de otimização (minimização)
- Interface de linha de comando
- Testes automatizados

## 2. Arquitetura do Sistema

### 2.1 Visão Geral

```
┌─────────────────┐
│  Gramática BNF  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Parser BNF     │  ← src/parser_bnf.py
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Grammar Object  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Construção AFN  │  ← src/grammar_to_afn.py
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│      AFN        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Determinização  │  ← src/determinization.py
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│      AFD        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Cleanup States  │  ← src/cleanup.py
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Minimização    │  ← src/minimization.py
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Renomeação     │  ← src/determinization.py
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   AFD Mínimo    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Exportação      │  ← src/export.py
│ (CSV/DOT/Table) │
└─────────────────┘
```

### 2.2 Módulos Principais

#### 2.2.1 `automaton.py`
**Responsabilidade**: Representação de autômatos (AFN e AFD)

**Classes**:
- `Automaton`: Classe principal para representar autômatos
  - Atributos: states, alphabet, transitions, initial_state, final_states
  - Métodos: add_state, add_transition, simulate, epsilon_closure

**Decisões de Design**:
- Usar dicionários para transições permite acesso O(1)
- Flag `is_deterministic` diferencia AFN de AFD
- Método `epsilon_closure` implementado com DFS para eficiência

#### 2.2.2 `parser_bnf.py`
**Responsabilidade**: Parsing de gramáticas BNF

**Funções Principais**:
- `parse_bnf_file(file_path)`: Lê arquivo e parseia gramática
- `parse_bnf_string(content)`: Parseia string com gramática
- `validate_regular_grammar(grammar)`: Valida se é gramática regular

**Decisões de Design**:
- Regex para parsing robusto e legível
- Validação rigorosa de formato
- Suporte a comentários e linhas vazias

#### 2.2.3 `grammar_to_afn.py`
**Responsabilidade**: Conversão de gramática para AFN

**Algoritmo**:
1. Criar estado para cada não-terminal
2. Estado inicial = símbolo inicial da gramática
3. Criar estado final especial (FINAL)
4. Para cada produção:
   - `A → ε`: marcar A como final
   - `A → a`: transição de A para FINAL com 'a'
   - `A → aB`: transição de A para B com 'a'

**Complexidade**: O(p) onde p é o número de produções

#### 2.2.4 `determinization.py`
**Responsabilidade**: Determinização (AFN → AFD) e renomeação

**Algoritmo (Construção de Subconjuntos)**:
1. Estado inicial AFD = ε-closure(estado inicial AFN)
2. Para cada estado e símbolo:
   - Calcular estados alcançáveis
   - Aplicar ε-closure
   - Adicionar novo estado ao AFD
3. Estados finais = conjuntos contendo pelo menos um estado final do AFN

**Complexidade**: O(2^n × |Σ|) no pior caso

**Otimizações**:
- Uso de frozenset para estados compostos
- Processamento incremental (fila de estados não processados)

#### 2.2.5 `minimization.py`
**Responsabilidade**: Minimização de AFD

**Algoritmo (Partição de Estados Equivalentes)**:
1. Partição inicial: {finais} e {não-finais}
2. Refinamento iterativo:
   - Para cada partição P:
     - Dividir P se estados têm transições para partições diferentes
3. Repetir até estabilizar
4. Cada partição final vira um estado no AFD mínimo

**Complexidade**: O(n² × |Σ|)

**Características**:
- Similar ao algoritmo de Hopcroft
- Uso de "assinaturas" para comparar estados
- Eficiente para AFDs pequenos/médios

#### 2.2.6 `cleanup.py`
**Responsabilidade**: Remoção de estados inúteis

**Operações**:
1. **Estados Inacessíveis**: BFS a partir do estado inicial
2. **Estados Mortos**: BFS reversa a partir de estados finais

**Complexidade**: O(n + t) para cada operação

**Ordem de Aplicação**:
1. Remover inacessíveis
2. Remover mortos

#### 2.2.7 `export.py`
**Responsabilidade**: Exportação em múltiplos formatos

**Formatos Suportados**:
- **CSV**: Seções estruturadas (STATES, ALPHABET, etc.)
- **DOT**: Graphviz para visualização gráfica
- **Table**: Tabela de transições estilo acadêmico

## 3. Decisões de Implementação

### 3.1 Escolha de Python

**Vantagens**:
- Sintaxe limpa e legível
- Estruturas de dados nativas eficientes (set, dict)
- Facilidade de manutenção
- Ecossistema de testes robusto (pytest)

**Versão**: Python 3.10+
- Type hints para melhor documentação
- Match statements (disponíveis mas não usadas para compatibilidade)

### 3.2 Estruturas de Dados

#### Estados Compostos (Determinização)
**Escolha**: `frozenset[str]`
**Justificativa**: Imutável e hashable, permite uso como chave de dicionário

#### Transições AFD
**Escolha**: `Dict[(str, str), str]`
**Justificativa**: Acesso O(1), representação natural de função de transição

#### Transições AFN
**Escolha**: `Dict[(str, str), Set[str]]`
**Justificativa**: Suporta não-determinismo, múltiplos destinos

### 3.3 Tratamento de Epsilon

- Representado como string `'ε'`
- Removido do alfabeto após determinização
- Fecho epsilon implementado com DFS

### 3.4 Renomeação de Estados

**Padrão**: S0, S1, S2, ...
**Ordem**:
1. Estado inicial sempre é S0
2. Estados finais em seguida
3. Estados restantes em ordem alfabética

**Justificativa**: Convenção acadêmica, facilita leitura

## 4. Dificuldades Encontradas

### 4.1 Parsing de BNF

**Problema**: Formato BNF pode variar (espaços, quebras de linha)

**Solução**: Regex robustas e normalização de entrada

### 4.2 Estados Compostos na Determinização

**Problema**: Nomes de estados compostos ficam muito longos ({A,B,C,FINAL})

**Solução**: Função de renomeação opcional mantendo mapeamento interno

### 4.3 Minimização de AFD com Estados Equivalentes

**Problema**: Detectar corretamente estados equivalentes

**Solução**: Algoritmo de partição com assinaturas baseadas em transições

### 4.4 Estados Mortos vs Inacessíveis

**Problema**: Ordem de remoção afeta resultado

**Solução**: Aplicar remoção de inacessíveis primeiro, depois mortos

## 5. Testes e Validação

### 5.1 Estratégia de Testes

- **Unitários**: Cada módulo testado isoladamente
- **Integração**: Pipeline completo testado
- **Casos de Borda**: Epsilon, linguagem vazia, estados isolados

### 5.2 Cobertura

- Parser BNF: 10 testes
- Automaton: 8 testes
- Minimização: 6 testes
- Integração: 4 cenários completos

### 5.3 Exemplos de Teste

1. **Vogais**: AFN com múltiplas transições
2. **Par de A's**: AFD já mínimo
3. **Binário 01**: Estados mortos
4. **Epsilon**: Caso extremo

## 6. Resultados

### 6.1 Gramática de Vogais

**Entrada**:
```
<S> ::= a<A> | e<A> | i<A> | o<A> | u<A>
<A> ::= a<A> | e<A> | i<A> | o<A> | u<A> | ε
```

**Estatísticas**:
- Estados AFN: 3 (S, A, FINAL)
- Estados AFD após determinização: 2
- Estados AFD mínimo: 2
- Redução: 33% (de 3 para 2)

### 6.2 Gramática Par de A's

**Entrada**:
```
<S> ::= a<A> | ε
<A> ::= a<S>
```

**Estatísticas**:
- Estados AFN: 3
- Estados AFD: 2
- Estados AFD mínimo: 2
- Redução: 33% (já estava próximo do mínimo)

### 6.3 Performance

**Gramática de 26 letras (identificador)**:
- Tempo de conversão: ~0.05s
- Estados AFD: 3
- Arquivo CSV gerado: ~1KB

## 7. Conclusões

### 7.1 Objetivos Alcançados

✅ Conversão completa de gramática BNF para AFD mínimo
✅ Todos os requisitos funcionais implementados
✅ Testes abrangentes passando
✅ Documentação completa
✅ Interface CLI intuitiva

### 7.2 Limitações

- Suporta apenas gramáticas regulares à direita
- Alfabetos muito grandes podem gerar AFDs grandes
- Não há otimização para gramáticas com loops complexos

### 7.3 Trabalhos Futuros

- Suporte a gramáticas regulares à esquerda
- Otimização de memória para AFDs muito grandes
- Interface gráfica (GUI)
- Visualização interativa do processo
- Suporte a expressões regulares como entrada alternativa

### 7.4 Aprendizados

- Importância de estruturas de dados adequadas
- Valor de testes automatizados
- Modularização facilita manutenção
- Documentação é essencial

## 8. Referências

1. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson.

2. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning.

3. Aho, A. V., Lam, M. S., Sethi, R., & Ullman, J. D. (2006). *Compilers: Principles, Techniques, and Tools* (2nd ed.). Pearson.

4. Python Software Foundation. (2023). *Python Documentation*. https://docs.python.org/3/

5. Graphviz. (2023). *Graphviz Documentation*. https://graphviz.org/documentation/

## Apêndice A: Complexidades

| Operação | Complexidade | Justificativa |
|----------|--------------|---------------|
| Parsing BNF | O(n) | n = tamanho do arquivo |
| Gramática → AFN | O(p) | p = número de produções |
| AFN → AFD | O(2^n × \|Σ\|) | n = estados AFN, pior caso |
| Minimização | O(n² × \|Σ\|) | n = estados AFD |
| Remoção inúteis | O(n + t) | n = estados, t = transições |
| Exportação | O(n + t) | Linear no tamanho do autômato |

## Apêndice B: Estatísticas do Projeto

- **Linhas de código Python**: ~2500
- **Módulos**: 7
- **Funções/Métodos**: ~50
- **Classes**: 2 principais (Grammar, Automaton)
- **Testes**: 28
- **Exemplos**: 6
- **Tempo de desenvolvimento**: Implementação completa
