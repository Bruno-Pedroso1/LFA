"""
Módulo para determinização de AFN em AFD.

Implementa o algoritmo de construção de subconjuntos (subset construction)
para converter um AFN em um AFD equivalente.

Algoritmo:
    1. Começar com o fecho epsilon do estado inicial
    2. Para cada conjunto de estados e cada símbolo do alfabeto:
       - Calcular todos os estados alcançáveis
       - Aplicar fecho epsilon
       - Adicionar novo conjunto como estado do AFD
    3. Repetir até não haver novos estados
    4. Estados finais: qualquer conjunto contendo um estado final do AFN
"""

from typing import Set, FrozenSet, Dict, List
from src.automaton import Automaton


def nfa_to_dfa(nfa: Automaton) -> Automaton:
    """
    Converte AFN em AFD equivalente usando construção de subconjuntos.
    
    Args:
        nfa: Autômato finito não-determinístico
    
    Returns:
        Autômato finito determinístico equivalente
    
    Complexidade: O(2^n * |Σ|) no pior caso, onde:
        - n é o número de estados do AFN
        - |Σ| é o tamanho do alfabeto
    """
    dfa = Automaton(is_deterministic=True)
    
    # Remover epsilon do alfabeto (não faz parte do alfabeto final)
    dfa.alphabet = nfa.alphabet - {'ε'}
    
    # Estado inicial do AFD: fecho epsilon do estado inicial do AFN
    initial_closure = nfa.epsilon_closure({nfa.initial_state})
    initial_state_name = _state_set_to_name(initial_closure)
    
    dfa.initial_state = initial_state_name
    dfa.add_state(initial_state_name)
    
    # Verificar se estado inicial é final
    if initial_closure & nfa.final_states:
        dfa.final_states.add(initial_state_name)
    
    # Mapeamento de conjunto de estados para nome de estado
    state_map: Dict[FrozenSet[str], str] = {
        frozenset(initial_closure): initial_state_name
    }
    
    # Fila de estados a processar
    unprocessed: List[FrozenSet[str]] = [frozenset(initial_closure)]
    processed: Set[FrozenSet[str]] = set()
    
    while unprocessed:
        current_set = unprocessed.pop(0)
        
        if current_set in processed:
            continue
        
        processed.add(current_set)
        current_state_name = state_map[current_set]
        
        # Para cada símbolo do alfabeto
        for symbol in sorted(dfa.alphabet):
            # Calcular estados alcançáveis
            next_states = set()
            for state in current_set:
                next_states.update(nfa.get_transitions(state, symbol))
            
            if not next_states:
                # Sem transição para este símbolo
                continue
            
            # Aplicar fecho epsilon
            next_closure = nfa.epsilon_closure(next_states)
            next_set = frozenset(next_closure)
            
            # Criar nome para o novo estado se necessário
            if next_set not in state_map:
                next_state_name = _state_set_to_name(next_closure)
                state_map[next_set] = next_state_name
                dfa.add_state(next_state_name)
                
                # Verificar se é estado final
                if next_closure & nfa.final_states:
                    dfa.final_states.add(next_state_name)
                
                # Adicionar à fila de processamento
                unprocessed.append(next_set)
            else:
                next_state_name = state_map[next_set]
            
            # Adicionar transição ao AFD
            dfa.add_transition(current_state_name, symbol, next_state_name)
    
    return dfa


def _state_set_to_name(state_set: Set[str]) -> str:
    """
    Converte um conjunto de estados em um nome de estado único.
    
    Args:
        state_set: Conjunto de estados do AFN
    
    Returns:
        Nome do estado (ex: "{A,B,C}")
    
    Complexidade: O(n log n) devido à ordenação
    """
    if not state_set:
        return "{∅}"
    
    # Ordenar para garantir consistência
    sorted_states = sorted(state_set)
    return "{" + ",".join(sorted_states) + "}"


def rename_states(dfa: Automaton, prefix: str = "S") -> Automaton:
    """
    Renomeia estados do AFD para formato consistente (S0, S1, S2, ...).
    
    Args:
        dfa: Autômato com estados a serem renomeados
        prefix: Prefixo para os novos nomes (padrão: "S")
    
    Returns:
        Novo autômato com estados renomeados
    
    Complexidade: O(n + t) onde n é o número de estados e t o número de transições
    """
    new_dfa = Automaton(is_deterministic=True)
    new_dfa.alphabet = dfa.alphabet.copy()
    
    # Criar mapeamento de nomes antigos para novos
    # Estado inicial sempre será S0
    state_mapping = {}
    counter = 0
    
    # Mapear estado inicial primeiro
    state_mapping[dfa.initial_state] = f"{prefix}{counter}"
    new_dfa.initial_state = f"{prefix}{counter}"
    counter += 1
    
    # Mapear estados finais em seguida (para facilitar identificação)
    for state in sorted(dfa.final_states):
        if state not in state_mapping:
            state_mapping[state] = f"{prefix}{counter}"
            counter += 1
    
    # Mapear estados restantes
    for state in sorted(dfa.states):
        if state not in state_mapping:
            state_mapping[state] = f"{prefix}{counter}"
            counter += 1
    
    # Adicionar estados renomeados
    for old_state, new_state in state_mapping.items():
        new_dfa.add_state(new_state)
        if old_state in dfa.final_states:
            new_dfa.final_states.add(new_state)
    
    # Adicionar transições renomeadas
    for (from_state, symbol), to_state in dfa.transitions.items():
        new_from = state_mapping[from_state]
        new_to = state_mapping[to_state]
        new_dfa.add_transition(new_from, symbol, new_to)
    
    return new_dfa


def print_dfa(dfa: Automaton) -> None:
    """
    Imprime o AFD de forma legível.
    
    Args:
        dfa: Autômato a ser impresso
    """
    print(f"Estados: {sorted(dfa.states)}")
    print(f"Alfabeto: {sorted(dfa.alphabet)}")
    print(f"Estado inicial: {dfa.initial_state}")
    print(f"Estados finais: {sorted(dfa.final_states)}")
    print("\nTransições:")
    
    # Agrupar transições por estado de origem
    transitions_by_state = {}
    for (from_state, symbol), to_state in dfa.transitions.items():
        if from_state not in transitions_by_state:
            transitions_by_state[from_state] = []
        transitions_by_state[from_state].append((symbol, to_state))
    
    for state in sorted(transitions_by_state.keys()):
        print(f"  {state}:")
        for symbol, to_state in sorted(transitions_by_state[state]):
            print(f"    --{symbol}--> {to_state}")
