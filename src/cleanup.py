"""
AQUI REMOVE ESTADOS INÚTEIS
"""

from typing import Set, Dict
from src.automaton import Automaton


def remove_unreachable_states(dfa: Automaton) -> Automaton:
    reachable = _find_reachable_states(dfa)
    
    clean_dfa = Automaton(is_deterministic=dfa.is_deterministic)
    clean_dfa.alphabet = dfa.alphabet.copy()
    clean_dfa.initial_state = dfa.initial_state
    
    for state in reachable:
        clean_dfa.add_state(state)
        if state in dfa.final_states:
            clean_dfa.final_states.add(state)
    
    if dfa.is_deterministic:
        for (from_state, symbol), to_state in dfa.transitions.items():
            if from_state in reachable and to_state in reachable:
                clean_dfa.add_transition(from_state, symbol, to_state)
    else:
        for (from_state, symbol), to_states in dfa.transitions.items():
            if from_state in reachable:
                reachable_targets = to_states & reachable
                for to_state in reachable_targets:
                    clean_dfa.add_transition(from_state, symbol, to_state)
    
    return clean_dfa


def _find_reachable_states(dfa: Automaton) -> Set[str]:
    reachable = {dfa.initial_state}
    queue = [dfa.initial_state]
    
    while queue:
        current = queue.pop(0)
        
        if dfa.is_deterministic:
            for (from_state, symbol), to_state in dfa.transitions.items():
                if from_state == current and to_state not in reachable:
                    reachable.add(to_state)
                    queue.append(to_state)
        else:
            for (from_state, symbol), to_states in dfa.transitions.items():
                if from_state == current:
                    for to_state in to_states:
                        if to_state not in reachable:
                            reachable.add(to_state)
                            queue.append(to_state)
    
    return reachable


def remove_dead_states(dfa: Automaton) -> Automaton:
    alive = _find_alive_states(dfa)
    
    clean_dfa = Automaton(is_deterministic=dfa.is_deterministic)
    clean_dfa.alphabet = dfa.alphabet.copy()
    clean_dfa.initial_state = dfa.initial_state
    
    for state in alive:
        clean_dfa.add_state(state)
        if state in dfa.final_states:
            clean_dfa.final_states.add(state)
    
    if dfa.is_deterministic:
        for (from_state, symbol), to_state in dfa.transitions.items():
            if from_state in alive and to_state in alive:
                clean_dfa.add_transition(from_state, symbol, to_state)
    else:
        for (from_state, symbol), to_states in dfa.transitions.items():
            if from_state in alive:
                alive_targets = to_states & alive
                for to_state in alive_targets:
                    clean_dfa.add_transition(from_state, symbol, to_state)
    
    return clean_dfa


def _find_alive_states(dfa: Automaton) -> Set[str]:
    reverse_transitions: Dict[str, Set[str]] = {state: set() for state in dfa.states}
    
    if dfa.is_deterministic:
        for (from_state, symbol), to_state in dfa.transitions.items():
            reverse_transitions[to_state].add(from_state)
    else:
        for (from_state, symbol), to_states in dfa.transitions.items():
            for to_state in to_states:
                reverse_transitions[to_state].add(from_state)
    
    alive = set(dfa.final_states)
    queue = list(dfa.final_states)
    
    while queue:
        current = queue.pop(0)
        
        for predecessor in reverse_transitions.get(current, set()):
            if predecessor not in alive:
                alive.add(predecessor)
                queue.append(predecessor)
    
    return alive


def remove_useless_states(dfa: Automaton) -> Automaton:
    dfa = remove_unreachable_states(dfa)
    
    dfa = remove_dead_states(dfa)
    
    return dfa


def print_cleanup_info(original: Automaton, cleaned: Automaton) -> None:
    removed = len(original.states) - len(cleaned.states)
    
    if removed > 0:
        print(f"Estados removidos: {removed}")
        print(f"Estados restantes: {len(cleaned.states)}")
        
        removed_states = original.states - cleaned.states
        if removed_states:
            print(f"Estados inúteis identificados: {sorted(removed_states)}")
    else:
        print("Nenhum estado inútil encontrado!")
