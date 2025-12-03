"""
Módulo para exportação de autômatos em diferentes formatos.

Suporta exportação em:
    - CSV: formato tabular contendo estados, alfabeto, transições, etc.
    - DOT: formato Graphviz para visualização gráfica
"""

import csv
from typing import TextIO
from src.automaton import Automaton


def export_to_csv(automaton: Automaton, file_path: str) -> None:
    """
    Exporta o autômato para formato CSV.
    
    O arquivo CSV contém:
        - Seção STATES: lista de estados
        - Seção ALPHABET: símbolos do alfabeto
        - Seção INITIAL: estado inicial
        - Seção FINAL: estados finais
        - Seção TRANSITIONS: transições no formato (origem, símbolo, destino)
    
    Args:
        automaton: Autômato a ser exportado
        file_path: Caminho do arquivo CSV de saída
    
    Complexidade: O(n + t) onde n é o número de estados e t o número de transições
    """
    with open(file_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        
        # Seção: Estados
        writer.writerow(['STATES'])
        for state in sorted(automaton.states):
            writer.writerow([state])
        writer.writerow([])  # Linha vazia
        
        # Seção: Alfabeto
        writer.writerow(['ALPHABET'])
        for symbol in sorted(automaton.alphabet):
            writer.writerow([symbol])
        writer.writerow([])
        
        # Seção: Estado inicial
        writer.writerow(['INITIAL'])
        writer.writerow([automaton.initial_state])
        writer.writerow([])
        
        # Seção: Estados finais
        writer.writerow(['FINAL'])
        for state in sorted(automaton.final_states):
            writer.writerow([state])
        writer.writerow([])
        
        # Seção: Transições
        writer.writerow(['TRANSITIONS'])
        writer.writerow(['Source', 'Symbol', 'Target'])
        
        if automaton.is_deterministic:
            # AFD: uma transição por linha
            for (from_state, symbol), to_state in sorted(automaton.transitions.items()):
                writer.writerow([from_state, symbol, to_state])
        else:
            # AFN: múltiplas transições possíveis
            for (from_state, symbol), to_states in sorted(automaton.transitions.items()):
                for to_state in sorted(to_states):
                    writer.writerow([from_state, symbol, to_state])


def export_to_dot(automaton: Automaton, file_path: str, title: str = "Automaton") -> None:
    """
    Exporta o autômato para formato DOT (Graphviz).
    
    O formato DOT pode ser convertido em imagem usando:
        dot -Tpng arquivo.dot -o arquivo.png
    
    Args:
        automaton: Autômato a ser exportado
        file_path: Caminho do arquivo DOT de saída
        title: Título do grafo
    
    Complexidade: O(n + t) onde n é o número de estados e t o número de transições
    """
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(f'digraph "{title}" {{\n')
        f.write('    rankdir=LR;\n')
        f.write('    node [shape=circle];\n\n')
        
        # Configurar nós
        # Estado inicial: seta de entrada
        f.write(f'    __start__ [shape=none, label=""];\n')
        f.write(f'    __start__ -> "{automaton.initial_state}";\n\n')
        
        # Estados finais: duplo círculo
        for state in sorted(automaton.final_states):
            f.write(f'    "{state}" [shape=doublecircle];\n')
        f.write('\n')
        
        # Agrupar transições por (origem, destino) para combinar labels
        transitions_map = {}
        
        if automaton.is_deterministic:
            for (from_state, symbol), to_state in automaton.transitions.items():
                key = (from_state, to_state)
                if key not in transitions_map:
                    transitions_map[key] = []
                transitions_map[key].append(symbol)
        else:
            for (from_state, symbol), to_states in automaton.transitions.items():
                for to_state in to_states:
                    key = (from_state, to_state)
                    if key not in transitions_map:
                        transitions_map[key] = []
                    transitions_map[key].append(symbol)
        
        # Escrever transições
        for (from_state, to_state), symbols in sorted(transitions_map.items()):
            label = ', '.join(sorted(symbols))
            f.write(f'    "{from_state}" -> "{to_state}" [label="{label}"];\n')
        
        f.write('}\n')


def export_transition_table(automaton: Automaton, file_path: str) -> None:
    """
    Exporta a tabela de transições em formato CSV legível.
    
    Formato de tabela de transições:
        Linhas: estados
        Colunas: símbolos do alfabeto
        Células: estado(s) de destino
    
    Args:
        automaton: Autômato a ser exportado
        file_path: Caminho do arquivo CSV de saída
    
    Complexidade: O(n * |Σ|) onde n é o número de estados e |Σ| o alfabeto
    """
    with open(file_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        
        # Cabeçalho
        alphabet_sorted = sorted(automaton.alphabet)
        header = ['State'] + alphabet_sorted
        writer.writerow(header)
        
        # Linhas (uma por estado)
        for state in sorted(automaton.states):
            row = [state]
            
            # Marcar estado especial
            markers = []
            if state == automaton.initial_state:
                markers.append('→')
            if state in automaton.final_states:
                markers.append('*')
            
            if markers:
                row[0] = f"{state} {''.join(markers)}"
            
            # Adicionar transições para cada símbolo
            for symbol in alphabet_sorted:
                if automaton.is_deterministic:
                    target = automaton.transitions.get((state, symbol), '-')
                    row.append(target if target != '-' else '-')
                else:
                    targets = automaton.transitions.get((state, symbol), set())
                    if targets:
                        row.append('{' + ','.join(sorted(targets)) + '}')
                    else:
                        row.append('-')
            
            writer.writerow(row)


def print_export_info(file_path: str, format_type: str) -> None:
    """
    Imprime informações sobre a exportação.
    
    Args:
        file_path: Caminho do arquivo exportado
        format_type: Tipo de formato (CSV, DOT, etc.)
    """
    print(f"Autômato exportado com sucesso!")
    print(f"Formato: {format_type}")
    print(f"Arquivo: {file_path}")
    
    if format_type == "DOT":
        print("\nPara gerar imagem PNG:")
        print(f"  dot -Tpng {file_path} -o {file_path.replace('.dot', '.png')}")
