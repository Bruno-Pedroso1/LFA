"""
CONVERTER GRAMÁTICAS BNF PARA ESTRUTURAS DE DADOS PYTHON
"""

import re
from typing import Dict, List, Set, Tuple


class Grammar:
    def __init__(self):
        self.productions: Dict[str, List[str]] = {}
        self.start_symbol: str = ""
        self.non_terminals: Set[str] = set()
        self.terminals: Set[str] = set()
    
    def __repr__(self):
        return f"Grammar(start={self.start_symbol}, productions={self.productions})"


def parse_bnf_file(file_path: str) -> Grammar:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    return parse_bnf_string(content)


def parse_bnf_string(content: str) -> Grammar:
    grammar = Grammar()
    lines = content.strip().split('\n')
    
    production_pattern = re.compile(r'<([^>]+)>\s*::=\s*(.+)')
    
    for line_num, line in enumerate(lines, 1):
        line = line.strip()
        
        if not line or line.startswith('#'):
            continue
        
        match = production_pattern.match(line)
        if not match:
            raise ValueError(
                f"Linha {line_num}: Formato inválido. "
                f"Esperado: <NonTerminal> ::= production"
            )
        
        non_terminal = match.group(1)
        productions_str = match.group(2)
        
        if not grammar.start_symbol:
            grammar.start_symbol = non_terminal
        
        grammar.non_terminals.add(non_terminal)
        
        alternatives = [alt.strip() for alt in productions_str.split('|')]
        
        for alternative in alternatives:
            if not alternative:
                raise ValueError(
                    f"Linha {line_num}: Alternativa vazia encontrada"
                )
            
            _extract_symbols(alternative, grammar)
            
            if non_terminal not in grammar.productions:
                grammar.productions[non_terminal] = []
            grammar.productions[non_terminal].append(alternative)
    
    if not grammar.start_symbol:
        raise ValueError("Gramática vazia: nenhuma produção encontrada")
    
    return grammar


def _extract_symbols(production: str, grammar: Grammar) -> None:
    non_terminal_pattern = re.compile(r'<([^>]+)>')
    
    non_terminals_found = non_terminal_pattern.findall(production)
    for nt in non_terminals_found:
        grammar.non_terminals.add(nt)
    
    temp = production
    temp = non_terminal_pattern.sub('', temp) 
    temp = temp.replace('ε', '') 
    temp = temp.strip()

    for char in temp:
        if char and not char.isspace():
            grammar.terminals.add(char)


def validate_regular_grammar(grammar: Grammar) -> Tuple[bool, str]:
  
    right_linear_pattern = re.compile(r'^[^<>]*(<[^>]+>)?$')
    
    for non_terminal, productions in grammar.productions.items():
        for production in productions:
            if production == 'ε':
                continue
            
            if not right_linear_pattern.match(production):
                return False, (
                    f"Produção '{non_terminal} ::= {production}' não é regular. "
                    f"Esperado formato: terminais seguidos de no máximo um não-terminal."
                )
            
            non_terminal_matches = re.findall(r'<[^>]+>', production)
            if len(non_terminal_matches) > 1:
                return False, (
                    f"Produção '{non_terminal} ::= {production}' tem múltiplos "
                    f"não-terminais. Gramática regular permite no máximo um."
                )
    
    return True, "Gramática é regular à direita"


def print_grammar(grammar: Grammar) -> None:
    print(f"Símbolo inicial: <{grammar.start_symbol}>")
    print(f"Não-terminais: {{{', '.join('<' + nt + '>' for nt in sorted(grammar.non_terminals))}}}")
    print(f"Terminais: {{{', '.join(sorted(grammar.terminals))}}}")
    print("\nProduções:")
    for non_terminal in sorted(grammar.productions.keys()):
        productions = grammar.productions[non_terminal]
        print(f"  <{non_terminal}> ::= {' | '.join(productions)}")
