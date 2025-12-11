"""
CONVERTER AFN PARA AFD
"""

from typing import Set, FrozenSet, Dict, List
from src.automaton import Automaton


def nfa_to_dfa(nfa: Automaton) -> Automaton:
    dfa = Automaton(is_deterministic=True)
    
    dfa.alphabet = nfa.alphabet - {'ε'}
    
    initial_closure = nfa.epsilon_closure({nfa.initial_state})
    initial_state_name = _state_set_to_name(initial_closure)
    
    dfa.initial_state = initial_state_name
    dfa.add_state(initial_state_name)
    
    if initial_closure & nfa.final_states:
        dfa.final_states.add(initial_state_name)
    
    state_map: Dict[FrozenSet[str], str] = {
        frozenset(initial_closure): initial_state_name
    }
    
    unprocessed: List[FrozenSet[str]] = [frozenset(initial_closure)]
    processed: Set[FrozenSet[str]] = set()
    
    while unprocessed:
        current_set = unprocessed.pop(0)
        
        if current_set in processed:
            continue
        
        processed.add(current_set)
        current_state_name = state_map[current_set]
        
        for symbol in sorted(dfa.alphabet):
            next_states = set()
            for state in current_set:
                next_states.update(nfa.get_transitions(state, symbol))
            
            if not next_states:
                continue
            
            next_closure = nfa.epsilon_closure(next_states)
            next_set = frozenset(next_closure)
            
            if next_set not in state_map:
                next_state_name = _state_set_to_name(next_closure)
                state_map[next_set] = next_state_name
                dfa.add_state(next_state_name)
                
                if next_closure & nfa.final_states:
                    dfa.final_states.add(next_state_name)
                
                unprocessed.append(next_set)
            else:
                next_state_name = state_map[next_set]
            
            dfa.add_transition(current_state_name, symbol, next_state_name)
    
    return dfa


def _state_set_to_name(state_set: Set[str]) -> str:
    if not state_set:
        return "{∅}"
    
    sorted_states = sorted(state_set)
    return "{" + ",".join(sorted_states) + "}"


def rename_states(dfa: Automaton, prefix: str = "S") -> Automaton:
    new_dfa = Automaton(is_deterministic=True)
    new_dfa.alphabet = dfa.alphabet.copy()
    
    state_mapping = {}
    counter = 0
    
    state_mapping[dfa.initial_state] = f"{prefix}{counter}"
    new_dfa.initial_state = f"{prefix}{counter}"
    counter += 1
    
    for state in sorted(dfa.final_states):
        if state not in state_mapping:
            state_mapping[state] = f"{prefix}{counter}"
            counter += 1
    
    for state in sorted(dfa.states):
        if state not in state_mapping:
            state_mapping[state] = f"{prefix}{counter}"
            counter += 1
    
    for old_state, new_state in state_mapping.items():
        new_dfa.add_state(new_state)
        if old_state in dfa.final_states:
            new_dfa.final_states.add(new_state)
    
    for (from_state, symbol), to_state in dfa.transitions.items():
        new_from = state_mapping[from_state]
        new_to = state_mapping[to_state]
        new_dfa.add_transition(new_from, symbol, new_to)
    
    return new_dfa


def print_dfa(dfa: Automaton) -> None:
    print(f"Estados: {sorted(dfa.states)}")
    print(f"Alfabeto: {sorted(dfa.alphabet)}")
    print(f"Estado inicial: {dfa.initial_state}")
    print(f"Estados finais: {sorted(dfa.final_states)}")
    print("\nTransições:")
    
    transitions_by_state = {}
    for (from_state, symbol), to_state in dfa.transitions.items():
        if from_state not in transitions_by_state:
            transitions_by_state[from_state] = []
        transitions_by_state[from_state].append((symbol, to_state))
    
    for state in sorted(transitions_by_state.keys()):
        print(f"  {state}:")
        for symbol, to_state in sorted(transitions_by_state[state]):
            print(f"    --{symbol}--> {to_state}")
