"""
Módulo para representação de autômatos finitos (AFN e AFD).

Define estruturas de dados para representar autômatos finitos
não-determinísticos (AFN) e determinísticos (AFD).
"""

from typing import Set, Dict, List, Tuple, FrozenSet
from dataclasses import dataclass, field


@dataclass
class Automaton:
    """
    Representa um autômato finito (AFN ou AFD).
    
    Attributes:
        states: Conjunto de estados
        alphabet: Alfabeto (símbolos de entrada)
        transitions: Dicionário de transições
            Para AFD: {(estado, símbolo): estado_destino}
            Para AFN: {(estado, símbolo): {estados_destino}}
        initial_state: Estado inicial
        final_states: Conjunto de estados finais
        is_deterministic: Flag indicando se é AFD
    """
    states: Set[str] = field(default_factory=set)
    alphabet: Set[str] = field(default_factory=set)
    transitions: Dict = field(default_factory=dict)
    initial_state: str = ""
    final_states: Set[str] = field(default_factory=set)
    is_deterministic: bool = False
    
    def add_state(self, state: str) -> None:
        """Adiciona um estado ao autômato."""
        self.states.add(state)
    
    def add_transition(self, from_state: str, symbol: str, to_state: str) -> None:
        """
        Adiciona uma transição ao autômato.
        
        Para AFN, permite múltiplas transições para o mesmo par (estado, símbolo).
        """
        self.states.add(from_state)
        self.states.add(to_state)
        
        if symbol != 'ε':
            self.alphabet.add(symbol)
        
        if self.is_deterministic:
            # AFD: apenas uma transição por (estado, símbolo)
            self.transitions[(from_state, symbol)] = to_state
        else:
            # AFN: múltiplas transições possíveis
            key = (from_state, symbol)
            if key not in self.transitions:
                self.transitions[key] = set()
            self.transitions[key].add(to_state)
    
    def get_transitions(self, state: str, symbol: str) -> Set[str]:
        """
        Retorna conjunto de estados alcançáveis de 'state' com 'symbol'.
        
        Args:
            state: Estado de origem
            symbol: Símbolo de transição
        
        Returns:
            Conjunto de estados destino (vazio se não houver transição)
        """
        key = (state, symbol)
        if self.is_deterministic:
            result = self.transitions.get(key)
            return {result} if result else set()
        else:
            return self.transitions.get(key, set())
    
    def epsilon_closure(self, states: Set[str]) -> Set[str]:
        """
        Calcula o fecho epsilon de um conjunto de estados.
        
        O fecho epsilon inclui todos os estados alcançáveis através de
        transições epsilon (ε) a partir dos estados dados.
        
        Args:
            states: Conjunto de estados inicial
        
        Returns:
            Conjunto de estados no fecho epsilon
        
        Complexidade: O(n²) onde n é o número de estados
        """
        closure = set(states)
        stack = list(states)
        
        while stack:
            state = stack.pop()
            epsilon_transitions = self.get_transitions(state, 'ε')
            
            for next_state in epsilon_transitions:
                if next_state not in closure:
                    closure.add(next_state)
                    stack.append(next_state)
        
        return closure
    
    def simulate(self, input_string: str, verbose: bool = False) -> Tuple[bool, List[str]]:
        """
        Simula a execução do autômato sobre uma string de entrada.
        
        Args:
            input_string: String a ser processada
            verbose: Se True, retorna o caminho de estados
        
        Returns:
            Tupla (aceita, caminho) onde:
                - aceita: True se a string é aceita
                - caminho: Lista de estados visitados
        
        Complexidade: O(n) para AFD, O(n * 2^m) para AFN
            onde n é o tamanho da string e m o número de estados
        """
        if not self.is_deterministic:
            return self._simulate_nfa(input_string, verbose)
        else:
            return self._simulate_dfa(input_string, verbose)
    
    def _simulate_dfa(self, input_string: str, verbose: bool) -> Tuple[bool, List[str]]:
        """Simula AFD."""
        current_state = self.initial_state
        path = [current_state]
        
        for symbol in input_string:
            if symbol not in self.alphabet:
                return False, path
            
            next_state = self.transitions.get((current_state, symbol))
            if next_state is None:
                return False, path
            
            current_state = next_state
            if verbose:
                path.append(current_state)
        
        accepted = current_state in self.final_states
        return accepted, path if verbose else []
    
    def _simulate_nfa(self, input_string: str, verbose: bool) -> Tuple[bool, List[str]]:
        """Simula AFN."""
        current_states = self.epsilon_closure({self.initial_state})
        path = [str(sorted(current_states))] if verbose else []
        
        for symbol in input_string:
            if symbol not in self.alphabet:
                return False, path
            
            next_states = set()
            for state in current_states:
                next_states.update(self.get_transitions(state, symbol))
            
            current_states = self.epsilon_closure(next_states)
            
            if not current_states:
                return False, path
            
            if verbose:
                path.append(str(sorted(current_states)))
        
        accepted = bool(current_states & self.final_states)
        return accepted, path if verbose else []
    
    def __repr__(self):
        return (
            f"Automaton(states={len(self.states)}, "
            f"alphabet={self.alphabet}, "
            f"deterministic={self.is_deterministic})"
        )
