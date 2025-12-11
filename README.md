
## INSTALAR
1. Clone ou baixe o repositório:
```bash
cd /home/linton69/Documentos/LFA
```

2. Instalar dependencias e o python3
```bash
sudo apt install python3
pip install pytest
```

3. Necessário para gerar as imagens mas não é obrigatório
```bash
`sudo apt install graphviz`
```

### COMO RODAR
<!-- na pasta examples deve criar a regra, já tem uns que vão servir como base, só precisa replicar. -->
<!-- exemplo de como funciona -->
```bash
python3 main.py --input examples/vogais.txt --output output/vogais.csv
```

### EXEMPLO COM IMG
<!-- no exemplo abaixo pra gerar a imagem é usando o  dot -Tpng output/vogais.dot -o output/vogais.png, tem que colocar pra aparecer no terminal pra ficar mais fácil eu acho -->

```bash
python3 main.py -i examples/vogais.txt -o output/vogais.csv -f csv \
    --dot output/vogais.dot --table output/vogais_table.csv --verbose
```

### EXEMPLO SIMULAR
<!-- depois do simulate coloque qualquer coisa pra ver se vai rejeitar ou aceitar -->
```bash
python3 main.py -i examples/vogais.txt -o output/vogais.csv --simulate "aeiou"
```


## FORMATO DE ENTRADA

As gramáticas devem estar em formato BNF:

```
<S> ::= a<A> | b<B>
<A> ::= a<A> | ε
<B> ::= b<B> | a
```

### SRC
Na pasta SRC que contém as funções, deve mostrar o que cada arquivo faz.

### ARQUIVOS SEM TEXTO/VAZIOS
Eles tem que existir, dentro deles diz o motivo, não pode ser apagado de forma alguma.

### Regras do Formato

- **Produções**: Use `::=` para separar lado esquerdo do direito
- **Não-terminais**: Envolva com `< >` (ex.: `<S>`, `<A>`)
- **Terminais**: Use símbolos literais (ex.: `a`, `b`, `0`, `1`)
- **Alternativas**: Separe com `|`
- **Epsilon**: Use `ε` ou linha vazia
- **Comentários**: Linhas começando com `#`

### Restrições

- A gramática deve ser **regular à direita**
- Formato válido: terminais seguidos de no máximo um não-terminal
- Exemplos válidos: `a`, `ab<S>`, `abc<T>`, `ε`
- Exemplos inválidos: `<S>a`, `<S><T>`, `a<S>b`


### CSV (formato estruturado)

```csv
STATES
S0
S1

ALPHABET
a
b

INITIAL
S0

FINAL
S1

TRANSITIONS
Source,Symbol,Target
S0,a,S1
```

### DOT (Graphviz)

```dot
digraph "AFD Mínimo" {
    rankdir=LR;
    node [shape=circle];
    
    __start__ [shape=none, label=""];
    __start__ -> "S0";
    
    "S1" [shape=doublecircle];
    
    "S0" -> "S1" [label="a"];
}
```

### Tabela de Transições

```csv
State,a,b
S0 →,S1,-
S1 *,-,S0
```

Legenda:
- `→` = Estado inicial
- `*` = Estado final
- `-` = Sem transição


### EXECUTA TUDO
<!-- isso só serve pra executar todos os testes do demo de uma vez, tem que corrigir esses formatos, acho que aquela referência que vimos não está funcionando como deveria, tenta ajustar isso, não entendi como funciona as exportações. -->

```bash
python3 demo.py
```

### EXECUTA INDIVIDUAL
<!-- faz todos os processos de uma vez mas só pra um arquivo especifico, no terminal vai ter que separar um por um (em andamento) -->

```bash
python3 main.py -i examples/vogais.txt -o output/vogais.csv --verbose
```
### NA PASTA DOCS MOSTRA REFERÊNCIAS


### DAQUI PRA BAIXO EXPLICA AS EXPORTAÇÕES, GRAMÁTICAS E COMO FUNCIONA OS ARQUIVOS

usage: main.py [-h] -i INPUT -o OUTPUT [-f {csv,dot,table}] [--table FILE]
               [--dot FILE] [--simulate STRING] [--verbose] [--no-cleanup]
               [--no-minimize] [--keep-names]

Opções:
  -i, --input INPUT          Arquivo de entrada (gramática BNF)
  -o, --output OUTPUT        Arquivo de saída (AFD mínimo)
  -f, --format {csv,dot,table}  Formato de saída (padrão: csv)
  --table FILE               Exportar tabela de transições
  --dot FILE                 Exportar arquivo DOT
  --simulate STRING          Simular AFD com string fornecida
  -v, --verbose              Mostrar informações detalhadas
  --no-cleanup               Não remover estados inúteis
  --no-minimize              Não aplicar minimização
  --keep-names               Manter nomes originais dos estados
```

### Adicionar Nova Gramática de Teste

1. Crie arquivo em `examples/nome.txt`
2. Siga o formato BNF descrito acima
3. Teste com: `python3 main.py -i examples/nome.txt -o output/nome.csv -v`

