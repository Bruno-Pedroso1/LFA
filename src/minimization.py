"""
Módulo para minimização de AFD.

Implementa o algoritmo de minimização baseado em partição de estados equivalentes
(similar ao algoritmo de Hopcroft).

Algoritmo:
    1. Particionar estados em finais e não-finais
    2. Refinar partições até que não haja mais refinamentos:
       - Dois estados estão na mesma partição se têm transições
         equivalentes para todos os símbolos do alfabeto
    3. Cada partição final vira um estado no AFD mínimo
    4. Mapear transições entre partições
"""

from typing import Set, List, Dict, FrozenSet
from src.automaton import Automaton


def minimize_dfa(dfa: Automaton) -> Automaton:
    """
    Minimiza um AFD usando algoritmo de partição de estados equivalentes.
    
    Args:
        dfa: Autômato finito determinístico
    
    Returns:
        AFD mínimo equivalente
    
    Complexidade: O(n² * |Σ|) onde n é o número de estados e |Σ| o alfabeto
    """
    if not dfa.is_deterministic:
        raise ValueError("Apenas AFD pode ser minimizado diretamente")
    
    # Passo 1: Criar partição inicial (finais vs não-finais)
    non_final_states = dfa.states - dfa.final_states
    
    partitions = []
    if non_final_states:
        partitions.append(frozenset(non_final_states))
    if dfa.final_states:
        partitions.append(frozenset(dfa.final_states))
    
    # Se há apenas uma partição ou nenhuma, o AFD já é mínimo
    if len(partitions) <= 1:
        return dfa
    
    # Passo 2: Refinar partições iterativamente
    changed = True
    while changed:
        changed = False
        new_partitions = []
        
        for partition in partitions:
            # Tentar dividir esta partição
            split_result = _split_partition(partition, partitions, dfa)
            
            if len(split_result) > 1:
                # Partição foi dividida
                changed = True
                new_partitions.extend(split_result)
            else:
                # Partição não foi dividida
                new_partitions.append(partition)
        
        partitions = new_partitions
    
    # Passo 3: Construir AFD mínimo a partir das partições
    minimized = _build_minimized_dfa(dfa, partitions)
    
    return minimized


def _split_partition(partition: FrozenSet[str], all_partitions: List[FrozenSet[str]], 
                     dfa: Automaton) -> List[FrozenSet[str]]:
    """
    Tenta dividir uma partição em subpartições baseadas nas transições.
    
    Dois estados estão na mesma subpartição se, para cada símbolo,
    transitam para estados na mesma partição.
    
    Args:
        partition: Partição a ser dividida
        all_partitions: Lista de todas as partições atuais
        dfa: AFD original
    
    Returns:
        Lista de subpartições (pode ter apenas uma se não houver divisão)
    
    Complexidade: O(n * |Σ|) onde n é o tamanho da partição
    """
    if len(partition) <= 1:
        return [partition]
    
    # Mapear cada estado para sua "assinatura" de transições
    signatures: Dict[tuple, Set[str]] = {}
    
    for state in partition:
        signature = _compute_signature(state, all_partitions, dfa)
        
        if signature not in signatures:
            signatures[signature] = set()
        signatures[signature].add(state)
    
    # Se todos têm a mesma assinatura, não há divisão
    if len(signatures) == 1:
        return [partition]
    
    # Criar novas partições baseadas nas assinaturas
    return [frozenset(states) for states in signatures.values()]


def _compute_signature(state: str, partitions: List[FrozenSet[str]], 
                      dfa: Automaton) -> tuple:
    """
    Computa a assinatura de um estado baseada em suas transições.
    
    A assinatura é uma tupla indicando, para cada símbolo do alfabeto,
    qual partição o estado transita.
    
    Args:
        state: Estado para computar assinatura
        partitions: Lista de partições atuais
        dfa: AFD original
    
    Returns:
        Tupla representando a assinatura do estado
    """
    signature = []
    
    for symbol in sorted(dfa.alphabet):
        target = dfa.transitions.get((state, symbol))
        
        if target is None:
            # Sem transição para este símbolo
            partition_index = -1
        else:
            # Encontrar em qual partição o estado destino está
            partition_index = _find_partition_index(target, partitions)
        
        signature.append(partition_index)
    
    return tuple(signature)


def _find_partition_index(state: str, partitions: List[FrozenSet[str]]) -> int:
    """
    Encontra o índice da partição contendo um estado.
    
    Args:
        state: Estado a procurar
        partitions: Lista de partições
    
    Returns:
        Índice da partição (ou -1 se não encontrado)
    """
    for i, partition in enumerate(partitions):
        if state in partition:
            return i
    return -1


def _build_minimized_dfa(original_dfa: Automaton, 
                        partitions: List[FrozenSet[str]]) -> Automaton:
    """
    Constrói o AFD mínimo a partir das partições.
    
    Args:
        original_dfa: AFD original
        partitions: Lista de partições finais
    
    Returns:
        AFD mínimo
    
    Complexidade: O(p * |Σ|) onde p é o número de partições
    """
    minimized = Automaton(is_deterministic=True)
    minimized.alphabet = original_dfa.alphabet.copy()
    
    # Mapear cada partição para um nome de estado
    partition_to_state: Dict[FrozenSet[str], str] = {}
    state_to_partition: Dict[str, FrozenSet[str]] = {}
    
    for i, partition in enumerate(partitions):
        state_name = f"P{i}"
        partition_to_state[partition] = state_name
        minimized.add_state(state_name)
        
        for state in partition:
            state_to_partition[state] = partition
    
    # Determinar estado inicial
    initial_partition = state_to_partition[original_dfa.initial_state]
    minimized.initial_state = partition_to_state[initial_partition]
    
    # Determinar estados finais
    for partition in partitions:
        if partition & original_dfa.final_states:
            state_name = partition_to_state[partition]
            minimized.final_states.add(state_name)
    
    # Construir transições
    # Para cada partição, pegar um estado representante e mapear suas transições
    for partition in partitions:
        representative = next(iter(partition))  # Pegar qualquer estado da partição
        from_state = partition_to_state[partition]
        
        for symbol in minimized.alphabet:
            target = original_dfa.transitions.get((representative, symbol))
            
            if target is not None:
                target_partition = state_to_partition[target]
                to_state = partition_to_state[target_partition]
                minimized.add_transition(from_state, symbol, to_state)
    
    return minimized


def print_minimization_info(original: Automaton, minimized: Automaton) -> None:
    """
    Imprime informações sobre o processo de minimização.
    
    Args:
        original: AFD original
        minimized: AFD minimizado
    """
    print(f"Estados originais: {len(original.states)}")
    print(f"Estados minimizados: {len(minimized.states)}")
    print(f"Redução: {len(original.states) - len(minimized.states)} estados removidos")
    
    if len(original.states) == len(minimized.states):
        print("O autômato já estava mínimo!")
