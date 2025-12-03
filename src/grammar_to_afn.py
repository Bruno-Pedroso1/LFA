"""
Módulo para converter gramáticas regulares em AFN.

Implementa o algoritmo de conversão de gramática regular à direita
em autômato finito não-determinístico equivalente.

Algoritmo:
    1. Para cada não-terminal, criar um estado
    2. Criar estado inicial correspondente ao símbolo inicial
    3. Criar estado final
    4. Para cada produção A -> aB, criar transição de A para B com símbolo a
    5. Para cada produção A -> a, criar transição de A para estado final com símbolo a
    6. Para cada produção A -> ε, marcar A como estado final
"""

import re
from typing import Set
from src.parser_bnf import Grammar
from src.automaton import Automaton


def grammar_to_nfa(grammar: Grammar) -> Automaton:
    """
    Converte uma gramática regular à direita em AFN equivalente.
    
    Args:
        grammar: Objeto Grammar contendo a gramática regular
    
    Returns:
        Objeto Automaton representando o AFN
    
    Raises:
        ValueError: Se a gramática não for regular
    
    Complexidade: O(p) onde p é o número total de produções
    """
    nfa = Automaton(is_deterministic=False)
    
    # Estado inicial corresponde ao símbolo inicial da gramática
    nfa.initial_state = grammar.start_symbol
    nfa.add_state(grammar.start_symbol)
    
    # Adicionar todos os não-terminais como estados
    for non_terminal in grammar.non_terminals:
        nfa.add_state(non_terminal)
    
    # Estado final especial (para produções que terminam em terminal)
    final_state = "FINAL"
    nfa.add_state(final_state)
    nfa.final_states.add(final_state)
    
    # Processar cada produção
    for non_terminal, productions in grammar.productions.items():
        for production in productions:
            _process_production(nfa, non_terminal, production, final_state)
    
    return nfa


def _process_production(nfa: Automaton, non_terminal: str, 
                       production: str, final_state: str) -> None:
    """
    Processa uma produção individual e adiciona transições ao AFN.
    
    Args:
        nfa: Autômato sendo construído
        non_terminal: Não-terminal da produção (lado esquerdo)
        production: Produção (lado direito)
        final_state: Estado final do autômato
    
    Formatos de produção tratados:
        - A -> ε (epsilon): marca A como estado final
        - A -> a (terminal): transição de A para FINAL com 'a'
        - A -> aB (terminal + não-terminal): transição de A para B com 'a'
        - A -> aaB (múltiplos terminais + não-terminal): estados intermediários
    """
    # Caso 1: Produção epsilon (A -> ε)
    if production.strip() == 'ε':
        nfa.final_states.add(non_terminal)
        return
    
    # Extrair não-terminais da produção
    non_terminal_pattern = re.compile(r'<([^>]+)>')
    non_terminals_found = non_terminal_pattern.findall(production)
    
    # Remover não-terminais para obter os terminais
    terminals_part = non_terminal_pattern.sub('', production).strip()
    
    # Caso 2: A -> a (apenas terminais, sem não-terminal)
    if not non_terminals_found:
        # Pode haver múltiplos terminais (ex: A -> ab)
        if len(terminals_part) == 1:
            # A -> a: transição simples para estado final
            nfa.add_transition(non_terminal, terminals_part, final_state)
        else:
            # A -> abc: criar estados intermediários
            current_state = non_terminal
            for i, symbol in enumerate(terminals_part):
                if i == len(terminals_part) - 1:
                    # Último símbolo: transição para estado final
                    nfa.add_transition(current_state, symbol, final_state)
                else:
                    # Símbolos intermediários: criar estado temporário
                    temp_state = f"{non_terminal}_temp_{i}"
                    nfa.add_transition(current_state, symbol, temp_state)
                    current_state = temp_state
        return
    
    # Caso 3: A -> aB ou A -> aaB (terminais seguidos de não-terminal)
    if len(non_terminals_found) == 1:
        target_non_terminal = non_terminals_found[0]
        
        if not terminals_part:
            # A -> B (sem terminais): transição epsilon
            nfa.add_transition(non_terminal, 'ε', target_non_terminal)
        elif len(terminals_part) == 1:
            # A -> aB: transição simples
            nfa.add_transition(non_terminal, terminals_part, target_non_terminal)
        else:
            # A -> abcB: criar estados intermediários
            current_state = non_terminal
            for i, symbol in enumerate(terminals_part):
                if i == len(terminals_part) - 1:
                    # Último símbolo: transição para o não-terminal
                    nfa.add_transition(current_state, symbol, target_non_terminal)
                else:
                    # Símbolos intermediários: criar estado temporário
                    temp_state = f"{non_terminal}_temp_{i}"
                    nfa.add_transition(current_state, symbol, temp_state)
                    current_state = temp_state
        return
    
    # Caso 4: Múltiplos não-terminais (não deveria ocorrer em gramática regular)
    raise ValueError(
        f"Produção '{non_terminal} ::= {production}' contém múltiplos "
        f"não-terminais e não é regular."
    )


def print_nfa(nfa: Automaton) -> None:
    """
    Imprime o AFN de forma legível.
    
    Args:
        nfa: Autômato a ser impresso
    """
    print(f"Estados: {sorted(nfa.states)}")
    print(f"Alfabeto: {sorted(nfa.alphabet)}")
    print(f"Estado inicial: {nfa.initial_state}")
    print(f"Estados finais: {sorted(nfa.final_states)}")
    print("\nTransições:")
    
    # Agrupar transições por estado de origem
    transitions_by_state = {}
    for (from_state, symbol), to_states in nfa.transitions.items():
        if from_state not in transitions_by_state:
            transitions_by_state[from_state] = []
        transitions_by_state[from_state].append((symbol, to_states))
    
    for state in sorted(transitions_by_state.keys()):
        print(f"  {state}:")
        for symbol, to_states in sorted(transitions_by_state[state]):
            to_states_str = ', '.join(sorted(to_states))
            print(f"    --{symbol}--> {{{to_states_str}}}")
