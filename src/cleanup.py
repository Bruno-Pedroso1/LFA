"""
Módulo para remoção de estados inúteis (inacessíveis e mortos).

Estados inacessíveis: não podem ser alcançados a partir do estado inicial.
Estados mortos: não podem alcançar nenhum estado final.

Essas operações devem ser aplicadas antes e/ou depois da minimização
para garantir um AFD realmente mínimo.
"""

from typing import Set, Dict
from src.automaton import Automaton


def remove_unreachable_states(dfa: Automaton) -> Automaton:
    """
    Remove estados inacessíveis do AFD.
    
    Um estado é inacessível se não pode ser alcançado a partir do estado inicial.
    
    Args:
        dfa: Autômato finito determinístico
    
    Returns:
        Novo AFD sem estados inacessíveis
    
    Complexidade: O(n + t) onde n é o número de estados e t o número de transições
    """
    # Encontrar todos os estados alcançáveis
    reachable = _find_reachable_states(dfa)
    
    # Criar novo autômato apenas com estados alcançáveis
    clean_dfa = Automaton(is_deterministic=dfa.is_deterministic)
    clean_dfa.alphabet = dfa.alphabet.copy()
    clean_dfa.initial_state = dfa.initial_state
    
    # Adicionar apenas estados alcançáveis
    for state in reachable:
        clean_dfa.add_state(state)
        if state in dfa.final_states:
            clean_dfa.final_states.add(state)
    
    # Adicionar apenas transições entre estados alcançáveis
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
    """
    Encontra todos os estados alcançáveis a partir do estado inicial.
    
    Usa busca em largura (BFS).
    
    Args:
        dfa: Autômato
    
    Returns:
        Conjunto de estados alcançáveis
    
    Complexidade: O(n + t) onde n é o número de estados e t o número de transições
    """
    reachable = {dfa.initial_state}
    queue = [dfa.initial_state]
    
    while queue:
        current = queue.pop(0)
        
        # Encontrar todos os estados alcançáveis a partir do estado atual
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
    """
    Remove estados mortos do AFD.
    
    Um estado é morto se não existe caminho dele para nenhum estado final.
    
    Args:
        dfa: Autômato finito determinístico
    
    Returns:
        Novo AFD sem estados mortos
    
    Complexidade: O(n + t) onde n é o número de estados e t o número de transições
    """
    # Encontrar todos os estados vivos
    alive = _find_alive_states(dfa)
    
    # Criar novo autômato apenas com estados vivos
    clean_dfa = Automaton(is_deterministic=dfa.is_deterministic)
    clean_dfa.alphabet = dfa.alphabet.copy()
    clean_dfa.initial_state = dfa.initial_state
    
    # Adicionar apenas estados vivos
    for state in alive:
        clean_dfa.add_state(state)
        if state in dfa.final_states:
            clean_dfa.final_states.add(state)
    
    # Adicionar apenas transições entre estados vivos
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
    """
    Encontra todos os estados vivos (que podem alcançar um estado final).
    
    Usa busca reversa a partir dos estados finais.
    
    Args:
        dfa: Autômato
    
    Returns:
        Conjunto de estados vivos
    
    Complexidade: O(n + t) onde n é o número de estados e t o número de transições
    """
    # Construir grafo reverso de transições
    reverse_transitions: Dict[str, Set[str]] = {state: set() for state in dfa.states}
    
    if dfa.is_deterministic:
        for (from_state, symbol), to_state in dfa.transitions.items():
            reverse_transitions[to_state].add(from_state)
    else:
        for (from_state, symbol), to_states in dfa.transitions.items():
            for to_state in to_states:
                reverse_transitions[to_state].add(from_state)
    
    # BFS reversa a partir dos estados finais
    alive = set(dfa.final_states)
    queue = list(dfa.final_states)
    
    while queue:
        current = queue.pop(0)
        
        # Adicionar todos os estados que transitam para o estado atual
        for predecessor in reverse_transitions.get(current, set()):
            if predecessor not in alive:
                alive.add(predecessor)
                queue.append(predecessor)
    
    return alive


def remove_useless_states(dfa: Automaton) -> Automaton:
    """
    Remove estados inacessíveis e mortos do AFD.
    
    Aplica remoção de estados inacessíveis primeiro, depois estados mortos.
    
    Args:
        dfa: Autômato finito determinístico
    
    Returns:
        Novo AFD sem estados inúteis
    
    Complexidade: O(n + t) onde n é o número de estados e t o número de transições
    """
    # Primeiro, remover estados inacessíveis
    dfa = remove_unreachable_states(dfa)
    
    # Depois, remover estados mortos
    dfa = remove_dead_states(dfa)
    
    return dfa


def print_cleanup_info(original: Automaton, cleaned: Automaton) -> None:
    """
    Imprime informações sobre a remoção de estados inúteis.
    
    Args:
        original: AFD original
        cleaned: AFD limpo
    """
    removed = len(original.states) - len(cleaned.states)
    
    if removed > 0:
        print(f"Estados removidos: {removed}")
        print(f"Estados restantes: {len(cleaned.states)}")
        
        # Identificar quais estados foram removidos
        removed_states = original.states - cleaned.states
        if removed_states:
            print(f"Estados inúteis identificados: {sorted(removed_states)}")
    else:
        print("Nenhum estado inútil encontrado!")
