"""
CONVERTE BNF PARA AFD MÍNIMO
"""

__version__ = "1.0.0"
__author__ = "LFA Project"

from src.automaton import Automaton
from src.parser_bnf import Grammar, parse_bnf_file, parse_bnf_string
from src.grammar_to_afn import grammar_to_nfa
from src.determinization import nfa_to_dfa, rename_states
from src.minimization import minimize_dfa
from src.cleanup import remove_useless_states, remove_unreachable_states, remove_dead_states
from src.export import export_to_csv, export_to_dot, export_transition_table

__all__ = [
    'Automaton',
    'Grammar',
    'parse_bnf_file',
    'parse_bnf_string',
    'grammar_to_nfa',
    'nfa_to_dfa',
    'rename_states',
    'minimize_dfa',
    'remove_useless_states',
    'remove_unreachable_states',
    'remove_dead_states',
    'export_to_csv',
    'export_to_dot',
    'export_transition_table',
]
