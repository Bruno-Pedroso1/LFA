"""
Testes unitários para o módulo parser_bnf.
"""

import pytest
import sys
import os

# Adicionar o diretório raiz ao path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.parser_bnf import parse_bnf_string, validate_regular_grammar, Grammar


class TestParserBNF:
    """Testes para parsing de gramáticas BNF."""
    
    def test_parse_simple_grammar(self):
        """Testa parsing de gramática simples."""
        content = """
        <S> ::= a<A>
        <A> ::= b
        """
        grammar = parse_bnf_string(content)
        
        assert grammar.start_symbol == "S"
        assert "S" in grammar.non_terminals
        assert "A" in grammar.non_terminals
        assert "a" in grammar.terminals
        assert "b" in grammar.terminals
        assert len(grammar.productions["S"]) == 1
        assert len(grammar.productions["A"]) == 1
    
    def test_parse_with_epsilon(self):
        """Testa parsing de gramática com epsilon."""
        content = """
        <S> ::= a<S> | ε
        """
        grammar = parse_bnf_string(content)
        
        assert "ε" in grammar.productions["S"]
        assert "a<S>" in grammar.productions["S"]
    
    def test_parse_with_alternatives(self):
        """Testa parsing de gramática com alternativas."""
        content = """
        <S> ::= a | b | c
        """
        grammar = parse_bnf_string(content)
        
        assert len(grammar.productions["S"]) == 3
        assert "a" in grammar.productions["S"]
        assert "b" in grammar.productions["S"]
        assert "c" in grammar.productions["S"]
    
    def test_parse_multiple_non_terminals(self):
        """Testa parsing com múltiplos não-terminais."""
        content = """
        <S> ::= a<A> | b<B>
        <A> ::= c
        <B> ::= d
        """
        grammar = parse_bnf_string(content)
        
        assert len(grammar.non_terminals) == 3
        assert "S" in grammar.non_terminals
        assert "A" in grammar.non_terminals
        assert "B" in grammar.non_terminals
    
    def test_parse_vogais_grammar(self):
        """Testa parsing da gramática de vogais."""
        content = """
        <S> ::= a<A> | e<A> | i<A> | o<A> | u<A>
        <A> ::= a<A> | e<A> | i<A> | o<A> | u<A> | ε
        """
        grammar = parse_bnf_string(content)
        
        assert grammar.start_symbol == "S"
        assert len(grammar.productions["S"]) == 5
        assert len(grammar.productions["A"]) == 6
        assert len(grammar.terminals) == 5  # a, e, i, o, u
    
    def test_validate_regular_grammar(self):
        """Testa validação de gramática regular."""
        content = """
        <S> ::= a<A>
        <A> ::= b
        """
        grammar = parse_bnf_string(content)
        is_valid, message = validate_regular_grammar(grammar)
        
        assert is_valid
        assert "regular" in message.lower()
    
    def test_invalid_format(self):
        """Testa detecção de formato inválido."""
        content = "S = a"  # Sem ::= e sem <>
        
        with pytest.raises(ValueError):
            parse_bnf_string(content)
    
    def test_empty_grammar(self):
        """Testa detecção de gramática vazia."""
        content = ""
        
        with pytest.raises(ValueError):
            parse_bnf_string(content)
    
    def test_comments_ignored(self):
        """Testa que comentários são ignorados."""
        content = """
        # Este é um comentário
        <S> ::= a
        # Outro comentário
        """
        grammar = parse_bnf_string(content)
        
        assert len(grammar.productions) == 1
        assert "S" in grammar.productions


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
