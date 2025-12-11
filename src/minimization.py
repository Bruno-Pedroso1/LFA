"""
MINIMIZA AFD
"""

from typing import Set, List, Dict, FrozenSet
from src.automaton import Automaton


def minimize_dfa(dfa: Automaton) -> Automaton:
    if not dfa.is_deterministic:
        raise ValueError("Apenas AFD pode ser minimizado diretamente")
    
    non_final_states = dfa.states - dfa.final_states
    
    partitions = []
    if non_final_states:
        partitions.append(frozenset(non_final_states))
    if dfa.final_states:
        partitions.append(frozenset(dfa.final_states))
    
    if len(partitions) <= 1:
        return dfa
    
    changed = True
    while changed:
        changed = False
        new_partitions = []
        
        for partition in partitions:
            split_result = _split_partition(partition, partitions, dfa)
            
            if len(split_result) > 1:
                changed = True
                new_partitions.extend(split_result)
            else:
                new_partitions.append(partition)
        
        partitions = new_partitions
    
    minimized = _build_minimized_dfa(dfa, partitions)
    
    return minimized


def _split_partition(partition: FrozenSet[str], all_partitions: List[FrozenSet[str]], 
                     dfa: Automaton) -> List[FrozenSet[str]]:
   
    if len(partition) <= 1:
        return [partition]
    
    signatures: Dict[tuple, Set[str]] = {}
    
    for state in partition:
        signature = _compute_signature(state, all_partitions, dfa)
        
        if signature not in signatures:
            signatures[signature] = set()
        signatures[signature].add(state)
    
    if len(signatures) == 1:
        return [partition]
    
    return [frozenset(states) for states in signatures.values()]


def _compute_signature(state: str, partitions: List[FrozenSet[str]], 
                      dfa: Automaton) -> tuple:
    signature = []
    
    for symbol in sorted(dfa.alphabet):
        target = dfa.transitions.get((state, symbol))
        
        if target is None:
            partition_index = -1
        else:
            partition_index = _find_partition_index(target, partitions)
        
        signature.append(partition_index)
    
    return tuple(signature)


def _find_partition_index(state: str, partitions: List[FrozenSet[str]]) -> int:
   
    for i, partition in enumerate(partitions):
        if state in partition:
            return i
    return -1


def _build_minimized_dfa(original_dfa: Automaton, 
                        partitions: List[FrozenSet[str]]) -> Automaton:

    minimized = Automaton(is_deterministic=True)
    minimized.alphabet = original_dfa.alphabet.copy()
    
    partition_to_state: Dict[FrozenSet[str], str] = {}
    state_to_partition: Dict[str, FrozenSet[str]] = {}
    
    for i, partition in enumerate(partitions):
        state_name = f"P{i}"
        partition_to_state[partition] = state_name
        minimized.add_state(state_name)
        
        for state in partition:
            state_to_partition[state] = partition
    
    initial_partition = state_to_partition[original_dfa.initial_state]
    minimized.initial_state = partition_to_state[initial_partition]
    
    for partition in partitions:
        if partition & original_dfa.final_states:
            state_name = partition_to_state[partition]
            minimized.final_states.add(state_name)
    
    for partition in partitions:
        representative = next(iter(partition))
        from_state = partition_to_state[partition]
        
        for symbol in minimized.alphabet:
            target = original_dfa.transitions.get((representative, symbol))
            
            if target is not None:
                target_partition = state_to_partition[target]
                to_state = partition_to_state[target_partition]
                minimized.add_transition(from_state, symbol, to_state)
    
    return minimized


def print_minimization_info(original: Automaton, minimized: Automaton) -> None:
    print(f"Estados originais: {len(original.states)}")
    print(f"Estados minimizados: {len(minimized.states)}")
    print(f"Redução: {len(original.states) - len(minimized.states)} estados removidos")
    
    if len(original.states) == len(minimized.states):
        print("O autômato já estava mínimo!")
