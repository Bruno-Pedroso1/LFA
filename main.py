#!/usr/bin/env python3
"""
Conversor de Gramática Regular BNF para AFD Mínimo.

Este programa converte uma gramática regular em formato BNF para um
autômato finito determinístico (AFD) mínimo equivalente.

Uso:
    python main.py --input entrada.txt --output afd_minimo.csv --format csv
    python main.py -i entrada.txt -o afd.dot -f dot
    python main.py -i entrada.txt -o afd.csv --simulate "aeiou"
"""

import argparse
import sys
import os
from typing import Optional

# Adicionar o diretório raiz ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.parser_bnf import parse_bnf_file, validate_regular_grammar, print_grammar
from src.grammar_to_afn import grammar_to_nfa, print_nfa
from src.determinization import nfa_to_dfa, rename_states, print_dfa
from src.minimization import minimize_dfa, print_minimization_info
from src.cleanup import remove_useless_states, print_cleanup_info
from src.export import export_to_csv, export_to_dot, export_transition_table, print_export_info


def main():
    """Função principal do programa."""
    parser = argparse.ArgumentParser(
        description='Converte gramática regular BNF em AFD mínimo',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  %(prog)s -i examples/vogais.txt -o output/vogais.csv -f csv
  %(prog)s -i examples/vogais.txt -o output/vogais.dot -f dot
  %(prog)s -i examples/vogais.txt -o output/vogais.csv --simulate "aeiou"
  %(prog)s -i examples/vogais.txt -o output/vogais.csv --table output/vogais_table.csv

Formatos de saída:
  csv   - Formato CSV com seções (STATES, ALPHABET, INITIAL, FINAL, TRANSITIONS)
  dot   - Formato Graphviz DOT para visualização gráfica
  table - Tabela de transições em formato CSV
        """
    )
    
    # Argumentos obrigatórios
    parser.add_argument(
        '-i', '--input',
        required=True,
        help='Arquivo de entrada contendo a gramática em formato BNF'
    )
    
    parser.add_argument(
        '-o', '--output',
        required=True,
        help='Arquivo de saída para o AFD mínimo'
    )
    
    # Argumentos opcionais
    parser.add_argument(
        '-f', '--format',
        choices=['csv', 'dot', 'table'],
        default='csv',
        help='Formato do arquivo de saída (padrão: csv)'
    )
    
    parser.add_argument(
        '--table',
        metavar='FILE',
        help='Exportar também tabela de transições para o arquivo especificado'
    )
    
    parser.add_argument(
        '--dot',
        metavar='FILE',
        help='Exportar também arquivo DOT para o arquivo especificado'
    )
    
    parser.add_argument(
        '--simulate',
        metavar='STRING',
        help='Simular o AFD com a string fornecida e mostrar resultado'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Mostrar informações detalhadas durante o processamento'
    )
    
    parser.add_argument(
        '--no-cleanup',
        action='store_true',
        help='Não remover estados inúteis antes da minimização'
    )
    
    parser.add_argument(
        '--no-minimize',
        action='store_true',
        help='Não aplicar minimização (apenas determinização)'
    )
    
    parser.add_argument(
        '--keep-names',
        action='store_true',
        help='Manter nomes originais dos estados (não renomear para S0, S1, ...)'
    )
    
    args = parser.parse_args()
    
    try:
        # Passo 1: Ler e parsear gramática
        if args.verbose:
            print("=" * 70)
            print("PASSO 1: Leitura e parsing da gramática BNF")
            print("=" * 70)
        
        grammar = parse_bnf_file(args.input)
        
        if args.verbose:
            print_grammar(grammar)
            print()
        
        # Validar se é gramática regular
        is_valid, message = validate_regular_grammar(grammar)
        if not is_valid:
            print(f"ERRO: {message}", file=sys.stderr)
            return 1
        
        if args.verbose:
            print(f"✓ {message}\n")
        
        # Passo 2: Construir AFN
        if args.verbose:
            print("=" * 70)
            print("PASSO 2: Construção do AFN a partir da gramática")
            print("=" * 70)
        
        nfa = grammar_to_nfa(grammar)
        
        if args.verbose:
            print_nfa(nfa)
            print()
        
        # Passo 3: Determinização (AFN → AFD)
        if args.verbose:
            print("=" * 70)
            print("PASSO 3: Determinização (AFN → AFD)")
            print("=" * 70)
        
        dfa = nfa_to_dfa(nfa)
        
        if args.verbose:
            print_dfa(dfa)
            print()
        
        # Passo 4: Remover estados inúteis (opcional)
        if not args.no_cleanup:
            if args.verbose:
                print("=" * 70)
                print("PASSO 4: Remoção de estados inúteis")
                print("=" * 70)
            
            dfa_before_cleanup = dfa
            dfa = remove_useless_states(dfa)
            
            if args.verbose:
                print_cleanup_info(dfa_before_cleanup, dfa)
                print()
        
        # Passo 5: Minimização (opcional)
        if not args.no_minimize:
            if args.verbose:
                print("=" * 70)
                print("PASSO 5: Minimização do AFD")
                print("=" * 70)
            
            dfa_before_min = dfa
            dfa = minimize_dfa(dfa)
            
            if args.verbose:
                print_minimization_info(dfa_before_min, dfa)
                print()
        
        # Passo 6: Remover estados inúteis novamente (após minimização)
        if not args.no_cleanup:
            dfa = remove_useless_states(dfa)
        
        # Passo 7: Renomear estados (opcional)
        if not args.keep_names:
            if args.verbose:
                print("=" * 70)
                print("PASSO 6: Renomeação de estados (S0, S1, ...)")
                print("=" * 70)
            
            dfa = rename_states(dfa, prefix="S")
            
            if args.verbose:
                print("Estados renomeados com sucesso!")
                print()
        
        # Passo 8: Exportar resultado
        if args.verbose:
            print("=" * 70)
            print("PASSO 7: Exportação do AFD mínimo")
            print("=" * 70)
        
        # Exportar no formato principal
        if args.format == 'csv':
            export_to_csv(dfa, args.output)
        elif args.format == 'dot':
            export_to_dot(dfa, args.output, title="AFD Mínimo")
        elif args.format == 'table':
            export_transition_table(dfa, args.output)
        
        if args.verbose:
            print_export_info(args.output, args.format.upper())
            print()
        
        # Exportações adicionais
        if args.table:
            export_transition_table(dfa, args.table)
            if args.verbose:
                print_export_info(args.table, "TABLE")
                print()
        
        if args.dot:
            export_to_dot(dfa, args.dot, title="AFD Mínimo")
            if args.verbose:
                print_export_info(args.dot, "DOT")
                print()
        
        # Passo 9: Simulação (opcional)
        if args.simulate:
            if args.verbose:
                print("=" * 70)
                print("PASSO 8: Simulação do AFD")
                print("=" * 70)
            
            input_string = args.simulate
            accepted, path = dfa.simulate(input_string, verbose=args.verbose)
            
            print(f"String de entrada: '{input_string}'")
            if args.verbose and path:
                print(f"Caminho: {' → '.join(path)}")
            print(f"Resultado: {'ACEITA ✓' if accepted else 'REJEITA ✗'}")
            print()
        
        # Resumo final
        if not args.verbose:
            print(f"✓ Conversão concluída com sucesso!")
            print(f"  AFD mínimo exportado para: {args.output}")
            print(f"  Estados: {len(dfa.states)}")
            print(f"  Alfabeto: {sorted(dfa.alphabet)}")
        else:
            print("=" * 70)
            print("RESUMO FINAL")
            print("=" * 70)
            print(f"Estados finais: {len(dfa.states)}")
            print(f"Alfabeto: {sorted(dfa.alphabet)}")
            print(f"Estado inicial: {dfa.initial_state}")
            print(f"Estados finais: {sorted(dfa.final_states)}")
            print(f"Transições: {len(dfa.transitions)}")
            print("=" * 70)
        
        return 0
    
    except FileNotFoundError:
        print(f"ERRO: Arquivo '{args.input}' não encontrado.", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"ERRO: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"ERRO INESPERADO: {e}", file=sys.stderr)
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
