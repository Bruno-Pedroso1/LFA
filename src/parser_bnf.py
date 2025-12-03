"""
Módulo para parsear gramáticas regulares em formato BNF.

Este módulo é responsável por ler arquivos contendo gramáticas em formato BNF
e convertê-las em uma estrutura de dados Python adequada para processamento.

Formato BNF esperado:
    - Produções com ::=
    - Alternativas separadas por |
    - Não-terminais entre < > (ex.: <S>)
    - Terminais como símbolos literais (ex.: a, b, 0)
    - ε representado por ε ou linha vazia

Exemplo:
    <S> ::= a<A> | b<B>
    <A> ::= a | ε
"""

import re
from typing import Dict, List, Set, Tuple


class Grammar:
    """
    Representa uma gramática regular.
    
    Attributes:
        productions: Dicionário mapeando não-terminais para lista de produções
        start_symbol: Símbolo inicial da gramática
        non_terminals: Conjunto de não-terminais
        terminals: Conjunto de terminais
    """
    
    def __init__(self):
        self.productions: Dict[str, List[str]] = {}
        self.start_symbol: str = ""
        self.non_terminals: Set[str] = set()
        self.terminals: Set[str] = set()
    
    def __repr__(self):
        return f"Grammar(start={self.start_symbol}, productions={self.productions})"


def parse_bnf_file(file_path: str) -> Grammar:
    """
    Lê e parseia um arquivo BNF contendo uma gramática regular.
    
    Args:
        file_path: Caminho para o arquivo BNF
    
    Returns:
        Objeto Grammar contendo a gramática parseada
    
    Raises:
        ValueError: Se o formato do arquivo for inválido
        FileNotFoundError: Se o arquivo não existir
    
    Complexidade: O(n) onde n é o número de caracteres no arquivo
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    return parse_bnf_string(content)


def parse_bnf_string(content: str) -> Grammar:
    """
    Parseia uma string contendo gramática BNF.
    
    Args:
        content: String contendo a gramática em formato BNF
    
    Returns:
        Objeto Grammar contendo a gramática parseada
    
    Raises:
        ValueError: Se o formato for inválido
    
    Complexidade: O(n) onde n é o número de caracteres na string
    """
    grammar = Grammar()
    lines = content.strip().split('\n')
    
    # Padrão para identificar produções: <NonTerminal> ::= production
    production_pattern = re.compile(r'<([^>]+)>\s*::=\s*(.+)')
    
    for line_num, line in enumerate(lines, 1):
        line = line.strip()
        
        # Ignorar linhas vazias e comentários
        if not line or line.startswith('#'):
            continue
        
        # Fazer match da produção
        match = production_pattern.match(line)
        if not match:
            raise ValueError(
                f"Linha {line_num}: Formato inválido. "
                f"Esperado: <NonTerminal> ::= production"
            )
        
        non_terminal = match.group(1)
        productions_str = match.group(2)
        
        # Definir símbolo inicial como o primeiro não-terminal encontrado
        if not grammar.start_symbol:
            grammar.start_symbol = non_terminal
        
        # Adicionar não-terminal ao conjunto
        grammar.non_terminals.add(non_terminal)
        
        # Dividir alternativas separadas por |
        alternatives = [alt.strip() for alt in productions_str.split('|')]
        
        # Processar cada alternativa
        for alternative in alternatives:
            if not alternative:
                raise ValueError(
                    f"Linha {line_num}: Alternativa vazia encontrada"
                )
            
            # Processar a produção para extrair terminais
            _extract_symbols(alternative, grammar)
            
            # Adicionar produção
            if non_terminal not in grammar.productions:
                grammar.productions[non_terminal] = []
            grammar.productions[non_terminal].append(alternative)
    
    if not grammar.start_symbol:
        raise ValueError("Gramática vazia: nenhuma produção encontrada")
    
    return grammar


def _extract_symbols(production: str, grammar: Grammar) -> None:
    """
    Extrai terminais e não-terminais de uma produção.
    
    Args:
        production: String contendo a produção
        grammar: Objeto Grammar para atualizar com os símbolos encontrados
    
    Complexidade: O(n) onde n é o comprimento da produção
    """
    # Padrão para não-terminais: <...>
    non_terminal_pattern = re.compile(r'<([^>]+)>')
    
    # Encontrar todos os não-terminais
    non_terminals_found = non_terminal_pattern.findall(production)
    for nt in non_terminals_found:
        grammar.non_terminals.add(nt)
    
    # Remover não-terminais e ε para encontrar terminais
    temp = production
    temp = non_terminal_pattern.sub('', temp)  # Remove não-terminais
    temp = temp.replace('ε', '')  # Remove epsilon
    temp = temp.strip()
    
    # Cada caractere restante é um terminal
    for char in temp:
        if char and not char.isspace():
            grammar.terminals.add(char)


def validate_regular_grammar(grammar: Grammar) -> Tuple[bool, str]:
    """
    Valida se a gramática é regular (linear à direita ou à esquerda).
    
    Uma gramática é regular à direita se todas as produções têm a forma:
        A -> aB ou A -> a ou A -> ε
    onde A, B são não-terminais e a é terminal.
    
    Args:
        grammar: Objeto Grammar a ser validado
    
    Returns:
        Tupla (is_valid, message) indicando se é válida e mensagem descritiva
    
    Complexidade: O(p) onde p é o número total de produções
    """
    # Padrão para gramática regular à direita
    # Formato: zero ou mais terminais, seguido de no máximo um não-terminal no final
    right_linear_pattern = re.compile(r'^[^<>]*(<[^>]+>)?$')
    
    for non_terminal, productions in grammar.productions.items():
        for production in productions:
            # ε é sempre válido
            if production == 'ε':
                continue
            
            # Verificar se é regular à direita
            if not right_linear_pattern.match(production):
                return False, (
                    f"Produção '{non_terminal} ::= {production}' não é regular. "
                    f"Esperado formato: terminais seguidos de no máximo um não-terminal."
                )
            
            # Verificar se há apenas um não-terminal e ele está no final
            non_terminal_matches = re.findall(r'<[^>]+>', production)
            if len(non_terminal_matches) > 1:
                return False, (
                    f"Produção '{non_terminal} ::= {production}' tem múltiplos "
                    f"não-terminais. Gramática regular permite no máximo um."
                )
    
    return True, "Gramática é regular à direita"


def print_grammar(grammar: Grammar) -> None:
    """
    Imprime a gramática de forma legível.
    
    Args:
        grammar: Objeto Grammar a ser impresso
    """
    print(f"Símbolo inicial: <{grammar.start_symbol}>")
    print(f"Não-terminais: {{{', '.join('<' + nt + '>' for nt in sorted(grammar.non_terminals))}}}")
    print(f"Terminais: {{{', '.join(sorted(grammar.terminals))}}}")
    print("\nProduções:")
    for non_terminal in sorted(grammar.productions.keys()):
        productions = grammar.productions[non_terminal]
        print(f"  <{non_terminal}> ::= {' | '.join(productions)}")
