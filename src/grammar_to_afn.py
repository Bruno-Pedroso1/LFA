"""
CONVERTE GRAMÁTICA REGULAR EM AFN
"""

import re
from typing import Set
from src.parser_bnf import Grammar
from src.automaton import Automaton


def grammar_to_nfa(grammar: Grammar) -> Automaton:
    nfa = Automaton(is_deterministic=False)
    
    nfa.initial_state = grammar.start_symbol
    nfa.add_state(grammar.start_symbol)
    
    for non_terminal in grammar.non_terminals:
        nfa.add_state(non_terminal)
    
    final_state = "FINAL"
    nfa.add_state(final_state)
    nfa.final_states.add(final_state)
    
    for non_terminal, productions in grammar.productions.items():
        for production in productions:
            _process_production(nfa, non_terminal, production, final_state)
    
    return nfa


def _process_production(nfa: Automaton, non_terminal: str, 
                       production: str, final_state: str) -> None:
    if production.strip() == 'ε':
        nfa.final_states.add(non_terminal)
        return
    
    non_terminal_pattern = re.compile(r'<([^>]+)>')
    non_terminals_found = non_terminal_pattern.findall(production)
    
    terminals_part = non_terminal_pattern.sub('', production).strip()
    
    if not non_terminals_found:
        if len(terminals_part) == 1:
            nfa.add_transition(non_terminal, terminals_part, final_state)
        else:
            current_state = non_terminal
            for i, symbol in enumerate(terminals_part):
                if i == len(terminals_part) - 1:
                    nfa.add_transition(current_state, symbol, final_state)
                else:
                    temp_state = f"{non_terminal}_temp_{i}"
                    nfa.add_transition(current_state, symbol, temp_state)
                    current_state = temp_state
        return
    
    if len(non_terminals_found) == 1:
        target_non_terminal = non_terminals_found[0]
        
        if not terminals_part:
            nfa.add_transition(non_terminal, 'ε', target_non_terminal)
        elif len(terminals_part) == 1:
            nfa.add_transition(non_terminal, terminals_part, target_non_terminal)
        else:
            current_state = non_terminal
            for i, symbol in enumerate(terminals_part):
                if i == len(terminals_part) - 1:
                    nfa.add_transition(current_state, symbol, target_non_terminal)
                else:
                    temp_state = f"{non_terminal}_temp_{i}"
                    nfa.add_transition(current_state, symbol, temp_state)
                    current_state = temp_state
        return
    
    raise ValueError(
        f"Produção '{non_terminal} ::= {production}' contém múltiplos "
        f"não-terminais e não é regular."
    )


def print_nfa(nfa: Automaton) -> None:
   
    print(f"Estados: {sorted(nfa.states)}")
    print(f"Alfabeto: {sorted(nfa.alphabet)}")
    print(f"Estado inicial: {nfa.initial_state}")
    print(f"Estados finais: {sorted(nfa.final_states)}")
    print("\nTransições:")
    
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
