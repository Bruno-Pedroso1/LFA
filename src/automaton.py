"""
DEFINE ESTRUTURAS DE DADOS PARA AUTÔMATOS FINITOS
"""

from typing import Set, Dict, List, Tuple, FrozenSet
from dataclasses import dataclass, field


@dataclass
class Automaton:
    states: Set[str] = field(default_factory=set)
    alphabet: Set[str] = field(default_factory=set)
    transitions: Dict = field(default_factory=dict)
    initial_state: str = ""
    final_states: Set[str] = field(default_factory=set)
    is_deterministic: bool = False
    
    def add_state(self, state: str) -> None:
        self.states.add(state)
    
    def add_transition(self, from_state: str, symbol: str, to_state: str) -> None:
        self.states.add(from_state)
        self.states.add(to_state)
        
        if symbol != 'ε':
            self.alphabet.add(symbol)
        
        if self.is_deterministic:
            self.transitions[(from_state, symbol)] = to_state
        else:
            key = (from_state, symbol)
            if key not in self.transitions:
                self.transitions[key] = set()
            self.transitions[key].add(to_state)
    
    def get_transitions(self, state: str, symbol: str) -> Set[str]:
        key = (state, symbol)
        if self.is_deterministic:
            result = self.transitions.get(key)
            return {result} if result else set()
        else:
            return self.transitions.get(key, set())
    
    def epsilon_closure(self, states: Set[str]) -> Set[str]:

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
        if not self.is_deterministic:
            return self._simulate_nfa(input_string, verbose)
        else:
            return self._simulate_dfa(input_string, verbose)
    
    def _simulate_dfa(self, input_string: str, verbose: bool) -> Tuple[bool, List[str]]:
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
