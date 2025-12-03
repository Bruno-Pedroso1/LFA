"""
Testes unitários para construção de AFN e determinização.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.parser_bnf import parse_bnf_string
from src.grammar_to_afn import grammar_to_nfa
from src.determinization import nfa_to_dfa, rename_states
from src.automaton import Automaton


class TestGrammarToNFA:
    """Testes para conversão de gramática em AFN."""
    
    def test_simple_grammar_to_nfa(self):
        """Testa conversão de gramática simples."""
        content = "<S> ::= a"
        grammar = parse_bnf_string(content)
        nfa = grammar_to_nfa(grammar)
        
        assert nfa.initial_state == "S"
        assert "FINAL" in nfa.final_states
        assert ("S", "a") in nfa.transitions
    
    def test_epsilon_production(self):
        """Testa produção com epsilon."""
        content = "<S> ::= ε"
        grammar = parse_bnf_string(content)
        nfa = grammar_to_nfa(grammar)
        
        assert "S" in nfa.final_states
    
    def test_recursive_production(self):
        """Testa produção recursiva."""
        content = """
        <S> ::= a<S> | ε
        """
        grammar = parse_bnf_string(content)
        nfa = grammar_to_nfa(grammar)
        
        assert ("S", "a") in nfa.transitions
        assert "S" in nfa.final_states


class TestDeterminization:
    """Testes para determinização de AFN."""
    
    def test_simple_nfa_to_dfa(self):
        """Testa conversão simples de AFN para AFD."""
        content = "<S> ::= a"
        grammar = parse_bnf_string(content)
        nfa = grammar_to_nfa(grammar)
        dfa = nfa_to_dfa(nfa)
        
        assert dfa.is_deterministic
        assert dfa.initial_state is not None
        assert len(dfa.final_states) > 0
    
    def test_dfa_accepts_correct_strings(self):
        """Testa que o AFD aceita strings corretas."""
        content = """
        <S> ::= a<A>
        <A> ::= b
        """
        grammar = parse_bnf_string(content)
        nfa = grammar_to_nfa(grammar)
        dfa = nfa_to_dfa(nfa)
        
        accepted, _ = dfa.simulate("ab")
        assert accepted
        
        accepted, _ = dfa.simulate("a")
        assert not accepted
        
        accepted, _ = dfa.simulate("abc")
        assert not accepted
    
    def test_rename_states(self):
        """Testa renomeação de estados."""
        content = "<S> ::= a"
        grammar = parse_bnf_string(content)
        nfa = grammar_to_nfa(grammar)
        dfa = nfa_to_dfa(nfa)
        renamed = rename_states(dfa, prefix="Q")
        
        assert renamed.initial_state == "Q0"
        assert all(state.startswith("Q") for state in renamed.states)


class TestAutomaton:
    """Testes para classe Automaton."""
    
    def test_automaton_creation(self):
        """Testa criação de autômato."""
        automaton = Automaton(is_deterministic=True)
        automaton.add_state("S0")
        automaton.initial_state = "S0"
        
        assert "S0" in automaton.states
        assert automaton.initial_state == "S0"
    
    def test_add_transition(self):
        """Testa adição de transição."""
        automaton = Automaton(is_deterministic=True)
        automaton.add_transition("S0", "a", "S1")
        
        assert ("S0", "a") in automaton.transitions
        assert "a" in automaton.alphabet
    
    def test_simulation(self):
        """Testa simulação de autômato."""
        # Criar AFD simples que aceita "ab"
        dfa = Automaton(is_deterministic=True)
        dfa.initial_state = "S0"
        dfa.add_state("S0")
        dfa.add_state("S1")
        dfa.add_state("S2")
        dfa.add_transition("S0", "a", "S1")
        dfa.add_transition("S1", "b", "S2")
        dfa.final_states.add("S2")
        
        accepted, _ = dfa.simulate("ab")
        assert accepted
        
        accepted, _ = dfa.simulate("a")
        assert not accepted


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
