"""
AQUI SÓ VAI EXPORTAR OS ARQUIVOS
"""

import csv
from typing import TextIO
from src.automaton import Automaton


def export_to_csv(automaton: Automaton, file_path: str) -> None:
    with open(file_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        
        writer.writerow(['STATES'])
        for state in sorted(automaton.states):
            writer.writerow([state])
        writer.writerow([]) 
        
        writer.writerow(['ALPHABET'])
        for symbol in sorted(automaton.alphabet):
            writer.writerow([symbol])
        writer.writerow([])
        
        writer.writerow(['INITIAL'])
        writer.writerow([automaton.initial_state])
        writer.writerow([])
        
        writer.writerow(['FINAL'])
        for state in sorted(automaton.final_states):
            writer.writerow([state])
        writer.writerow([])
        
        writer.writerow(['TRANSITIONS'])
        writer.writerow(['Source', 'Symbol', 'Target'])
        
        if automaton.is_deterministic:
            for (from_state, symbol), to_state in sorted(automaton.transitions.items()):
                writer.writerow([from_state, symbol, to_state])
        else:
            for (from_state, symbol), to_states in sorted(automaton.transitions.items()):
                for to_state in sorted(to_states):
                    writer.writerow([from_state, symbol, to_state])


def export_to_dot(automaton: Automaton, file_path: str, title: str = "Automaton") -> None:
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(f'digraph "{title}" {{\n')
        f.write('    rankdir=LR;\n')
        f.write('    node [shape=circle];\n\n')
        
        f.write(f'    __start__ [shape=none, label=""];\n')
        f.write(f'    __start__ -> "{automaton.initial_state}";\n\n')
        
        for state in sorted(automaton.final_states):
            f.write(f'    "{state}" [shape=doublecircle];\n')
        f.write('\n')
        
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
        
        for (from_state, to_state), symbols in sorted(transitions_map.items()):
            label = ', '.join(sorted(symbols))
            f.write(f'    "{from_state}" -> "{to_state}" [label="{label}"];\n')
        
        f.write('}\n')


def export_transition_table(automaton: Automaton, file_path: str) -> None:
    with open(file_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        
        alphabet_sorted = sorted(automaton.alphabet)
        header = ['State'] + alphabet_sorted
        writer.writerow(header)
        
        for state in sorted(automaton.states):
            row = [state]
            
            markers = []
            if state == automaton.initial_state:
                markers.append('→')
            if state in automaton.final_states:
                markers.append('*')
            
            if markers:
                row[0] = f"{state} {''.join(markers)}"
            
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
    print(f"Autômato exportado com sucesso!")
    print(f"Formato: {format_type}")
    print(f"Arquivo: {file_path}")
    
    if format_type == "DOT":
        print("\nPara gerar imagem PNG:")
        print(f"  dot -Tpng {file_path} -o {file_path.replace('.dot', '.png')}")
