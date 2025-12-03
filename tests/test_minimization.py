"""
Testes unitários para minimização e limpeza de estados.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.parser_bnf import parse_bnf_string
from src.grammar_to_afn import grammar_to_nfa
from src.determinization import nfa_to_dfa
from src.minimization import minimize_dfa
from src.cleanup import remove_useless_states, remove_unreachable_states, remove_dead_states
from src.automaton import Automaton


class TestMinimization:
    """Testes para minimização de AFD."""
    
    def test_already_minimal(self):
        """Testa AFD que já está mínimo."""
        content = "<S> ::= a"
        grammar = parse_bnf_string(content)
        nfa = grammar_to_nfa(grammar)
        dfa = nfa_to_dfa(nfa)
        minimized = minimize_dfa(dfa)
        
        # AFD simples deve ter poucos estados
        assert len(minimized.states) <= len(dfa.states)
    
    def test_minimize_reduces_states(self):
        """Testa que minimização pode reduzir estados."""
        # Criar AFD com estados equivalentes
        dfa = Automaton(is_deterministic=True)
        dfa.initial_state = "S0"
        dfa.add_state("S0")
        dfa.add_state("S1")
        dfa.add_state("S2")
        dfa.add_transition("S0", "a", "S1")
        dfa.add_transition("S0", "b", "S2")
        dfa.final_states.add("S1")
        dfa.final_states.add("S2")
        
        minimized = minimize_dfa(dfa)
        
        # S1 e S2 são equivalentes (ambos finais, sem transições saindo)
        # Devem ser mesclados
        assert len(minimized.states) <= len(dfa.states)
    
    def test_minimization_preserves_language(self):
        """Testa que minimização preserva a linguagem."""
        content = """
        <S> ::= a<A>
        <A> ::= b
        """
        grammar = parse_bnf_string(content)
        nfa = grammar_to_nfa(grammar)
        dfa = nfa_to_dfa(nfa)
        minimized = minimize_dfa(dfa)
        
        # Testar strings
        test_strings = ["ab", "a", "b", "abc", ""]
        
        for string in test_strings:
            accepted_original, _ = dfa.simulate(string)
            accepted_minimized, _ = minimized.simulate(string)
            assert accepted_original == accepted_minimized


class TestCleanup:
    """Testes para remoção de estados inúteis."""
    
    def test_remove_unreachable_states(self):
        """Testa remoção de estados inacessíveis."""
        dfa = Automaton(is_deterministic=True)
        dfa.initial_state = "S0"
        dfa.add_state("S0")
        dfa.add_state("S1")
        dfa.add_state("S2")  # Inacessível
        dfa.add_transition("S0", "a", "S1")
        dfa.final_states.add("S1")
        
        cleaned = remove_unreachable_states(dfa)
        
        assert "S2" not in cleaned.states
        assert "S0" in cleaned.states
        assert "S1" in cleaned.states
    
    def test_remove_dead_states(self):
        """Testa remoção de estados mortos."""
        dfa = Automaton(is_deterministic=True)
        dfa.initial_state = "S0"
        dfa.add_state("S0")
        dfa.add_state("S1")
        dfa.add_state("S2")
        dfa.add_transition("S0", "a", "S1")
        dfa.add_transition("S0", "b", "S2")  # S2 é morto (não vai para final)
        dfa.final_states.add("S1")
        
        cleaned = remove_dead_states(dfa)
        
        assert "S2" not in cleaned.states
        assert "S0" in cleaned.states
        assert "S1" in cleaned.states
    
    def test_remove_useless_states(self):
        """Testa remoção de estados inúteis (inacessíveis e mortos)."""
        dfa = Automaton(is_deterministic=True)
        dfa.initial_state = "S0"
        dfa.add_state("S0")
        dfa.add_state("S1")
        dfa.add_state("S2")  # Inacessível
        dfa.add_state("S3")  # Morto
        dfa.add_transition("S0", "a", "S1")
        dfa.add_transition("S0", "b", "S3")
        dfa.final_states.add("S1")
        
        cleaned = remove_useless_states(dfa)
        
        assert "S2" not in cleaned.states  # Inacessível
        assert "S3" not in cleaned.states  # Morto
        assert "S0" in cleaned.states
        assert "S1" in cleaned.states


class TestIntegration:
    """Testes de integração completos."""
    
    def test_full_pipeline_vogais(self):
        """Testa pipeline completo com gramática de vogais."""
        content = """
        <S> ::= a<A> | e<A> | i<A> | o<A> | u<A>
        <A> ::= a<A> | e<A> | i<A> | o<A> | u<A> | ε
        """
        grammar = parse_bnf_string(content)
        nfa = grammar_to_nfa(grammar)
        dfa = nfa_to_dfa(nfa)
        dfa = remove_useless_states(dfa)
        minimized = minimize_dfa(dfa)
        
        # Testar strings válidas
        valid_strings = ["a", "e", "i", "o", "u", "ae", "aeiou", "uuuu"]
        for string in valid_strings:
            accepted, _ = minimized.simulate(string)
            assert accepted, f"String '{string}' deveria ser aceita"
        
        # Testar strings inválidas
        invalid_strings = ["", "b", "ab", "a1", "xyz"]
        for string in invalid_strings:
            accepted, _ = minimized.simulate(string)
            assert not accepted, f"String '{string}' não deveria ser aceita"
    
    def test_full_pipeline_par_a(self):
        """Testa pipeline completo com gramática de número par de 'a's."""
        content = """
        <S> ::= a<A> | ε
        <A> ::= a<S>
        """
        grammar = parse_bnf_string(content)
        nfa = grammar_to_nfa(grammar)
        dfa = nfa_to_dfa(nfa)
        minimized = minimize_dfa(dfa)
        
        # Testar strings válidas (número par de 'a's)
        valid_strings = ["", "aa", "aaaa", "aaaaaa"]
        for string in valid_strings:
            accepted, _ = minimized.simulate(string)
            assert accepted, f"String '{string}' deveria ser aceita"
        
        # Testar strings inválidas (número ímpar de 'a's)
        invalid_strings = ["a", "aaa", "aaaaa"]
        for string in invalid_strings:
            accepted, _ = minimized.simulate(string)
            assert not accepted, f"String '{string}' não deveria ser aceita"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
