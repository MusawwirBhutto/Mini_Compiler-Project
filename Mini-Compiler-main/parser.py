import ply.yacc as yacc
from lexer import tokens
from anytree import Node, RenderTree

# --- Global Data Structures ---
symbol_table = {}      # Stores {'x': 'int'}
tac_code = []          # Stores 3-Address Code
semantic_errors = []   # Stores ["Error: Variable x not declared"]
temp_count = 0

def new_temp():
    global temp_count
    temp_count += 1
    return f"T{temp_count}"

def emit(op, arg1='', arg2='', result=''):
    tac_code.append(f"{result} = {arg1} {op} {arg2}".strip())

class ParsedObject:
    def __init__(self, value, node, dtype=None):
        self.value = value      # The variable name or temp (e.g., "T1")
        self.node = node        # The tree node for visualization
        self.dtype = dtype      # The type: 'int', 'float', or 'char'


def p_program(p):
    '''program : statements'''
    p[0] = p[1]

def p_statements(p):
    '''statements : statements statement
                  | statement'''
    if len(p) == 3:
        new_node = Node("Statements", children=[p[1].node, p[2].node])
        p[0] = ParsedObject(None, new_node)
    else:
        p[0] = p[1]

def p_statement(p):
    '''statement : declaration
                 | assignment
                 | print_statement'''
    p[0] = p[1]

def p_declaration(p):
    '''declaration : type ID SEMICOLON
                   | type ID ASSIGN expression SEMICOLON'''
    var_type = p[1].value  # 'int' or 'float'
    var_name = p[2]
    
    decl_node = Node(f"Decl: {var_type} {var_name}")
    
    if var_name in symbol_table:
        semantic_errors.append(f"Error: Variable '{var_name}' already declared.")
    else:
        symbol_table[var_name] = var_type
        
        if len(p) > 4:
            expr = p[4]
            # If trying to assign float to int
            if var_type == 'int' and expr.dtype == 'float':
                semantic_errors.append(f"Error: Type Mismatch. Cannot assign FLOAT to INT '{var_name}'")
            
            emit('', expr.value, '', var_name)
            decl_node.children = [expr.node]
    
    p[0] = ParsedObject(var_name, decl_node, var_type)

def p_type(p):
    '''type : INT
            | FLOAT
            | CHAR'''
    p[0] = ParsedObject(p[1], Node(f"Type: {p[1]}"), p[1])

def p_assignment(p):
    '''assignment : ID ASSIGN expression SEMICOLON'''
    var_name = p[1]
    expr = p[3]
    
    assign_node = Node("Assignment (=)", children=[Node(f"ID: {var_name}"), expr.node])

    if var_name not in symbol_table:
        semantic_errors.append(f"Error: Variable '{var_name}' not declared.")
        p[0] = ParsedObject(var_name, assign_node, 'error')
        return

    var_type = symbol_table[var_name]

    if var_type == 'int' and expr.dtype == 'float':
        semantic_errors.append(f"Error: Type Mismatch. Cannot assign FLOAT to INT '{var_name}'")
    
    emit('', expr.value, '', var_name)
    p[0] = ParsedObject(var_name, assign_node, var_type)

def p_expression_binop(p):
    '''expression : expression PLUS expression
                  | expression MINUS expression
                  | expression TIMES expression
                  | expression DIVIDE expression'''
    left = p[1]
    op = p[2]
    right = p[3]
    
    temp = new_temp()
    emit(op, left.value, right.value, temp)
    
    op_node = Node(f"Op: {op}", children=[left.node, right.node])
    
    result_type = 'int'
    if left.dtype == 'float' or right.dtype == 'float':
        result_type = 'float'

    p[0] = ParsedObject(temp, op_node, result_type)

def p_expression_number_int(p):
    '''expression : NUMBER_INT'''
    p[0] = ParsedObject(str(p[1]), Node(f"Num: {p[1]}"), 'int')

def p_expression_number_float(p):
    '''expression : NUMBER_FLOAT'''
    p[0] = ParsedObject(str(p[1]), Node(f"Num: {p[1]}"), 'float')

def p_expression_id(p):
    '''expression : ID'''
    var_name = p[1]
    var_type = 'error'
    
    if var_name not in symbol_table:
        semantic_errors.append(f"Error: Variable '{var_name}' used but not declared.")
    else:
        var_type = symbol_table[var_name]

    p[0] = ParsedObject(var_name, Node(f"ID: {var_name}"), var_type)

def p_print_statement(p):
    '''print_statement : PRINT LPAREN expression RPAREN SEMICOLON'''
    expr = p[3]
    emit('PRINT', expr.value)
    p[0] = ParsedObject(None, Node("Print", children=[expr.node]))

def p_error(p):
    if p:
        semantic_errors.append(f"Syntax error at '{p.value}'")
    else:
        semantic_errors.append("Syntax error at EOF")

parser = yacc.yacc()