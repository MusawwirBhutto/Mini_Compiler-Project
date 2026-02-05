import sys
# Import lexer and parser logic
from lexer import lexer
from parser import parser, symbol_table, tac_code, semantic_errors
# Import the library for printing the tree (Bonus Mark)
from anytree import RenderTree

def run_compiler(filename):
    print(f"\n{'='*20} Testing {filename} {'='*20}")
    
    # --- 1. Read the file ---
    try:
        with open(filename, 'r') as file:
            input_code = file.read()
    except FileNotFoundError:
        print(f"Error: File {filename} not found.")
        return

    symbol_table.clear()
    tac_code.clear()
    semantic_errors.clear() 

    print("--- Phase 1: Tokens ---")
    lexer.input(input_code)
    while True:
        tok = lexer.token()
        if not tok: break
        print(tok)

    print("\n--- Phase 2: Parse Tree Visualization ---")
    result = parser.parse(input_code)
    
    if semantic_errors:
        print("\n!!! COMPILATION FAILED WITH ERRORS !!!")
        for err in semantic_errors:
            print(f"[ERROR] {err}")
        return 

    if result and hasattr(result, 'node'):
        for pre, fill, node in RenderTree(result.node):
            print("%s%s" % (pre, node.name))
    else:
        print("Parse failed or returned no tree.")

    print("\n--- Phase 3: Symbol Table ---")
    print(symbol_table)

    print("\n--- Phase 4: 3-Address Code (TAC) ---")
    for line in tac_code:
        print(line)

    print("\n--- Phase 5: Target Machine Code (Stack VM) ---")
    for line in tac_code:
        parts = line.split()
        
        if parts[0] == 'PRINT':
            print(f"PUSH {parts[1]}")
            print("OUT")
            
        elif len(parts) == 3 and parts[1] == '=': 
            print(f"PUSH {parts[2]}")
            print(f"POP {parts[0]}")
            
        elif len(parts) == 5: 
            op_map = {
                '+': 'ADD', '-': 'SUB', '*': 'MUL', '/': 'DIV', 
                '<': 'LT', '>': 'GT', '<=': 'LE', '>=': 'GE', '==': 'EQ'
            }
            op = parts[3]
            print(f"PUSH {parts[2]}")
            print(f"PUSH {parts[4]}") 
            print(f"{op_map.get(op, 'UNKNOWN')}") 
            print(f"POP {parts[0]}")   

# --- Execution Loop ---
test_files = [
    'test_arithmetic.txt',
    'test_conditional.txt',
    'test_loop.txt',
    'test_error_undeclared.txt', 
    'test_error_type.txt'
]

for t in test_files:
    run_compiler(t)