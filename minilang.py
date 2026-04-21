import ply.lex as lex

tokens = (
    'ID', 'NUM', 'PLUS', 'MINUS', 'TIMES', 'DIVIDE', 'LPAREN', 'RPAREN',
    'AND', 'OR', 'NOT', 'LT', 'LE', 'GT', 'GE', 'EQ', 'NE', 'TRUE', 'FALSE'
)


t_PLUS = r'\+'
t_MINUS = r'\-'
t_TIMES = r'\*'
t_DIVIDE = r'/'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_AND = r'&&'
t_OR = r'\|\|'
t_NOT = r'!'
t_LT = r'<'
t_LE = r'<='
t_GT = r'>'
t_GE = r'>='
t_EQ = r'=='
t_NE = r'!='
t_TRUE = r'true'
t_FALSE = r'false'
t_ID = r'[a-zA-Z_][a-zA-Z0-9_]*'
t_NUM = r'[0-9]+'

#ignorar saltos de espacio
t_ignore = r'\t'

def t_errores(t):
    print(f"Caracter invalido: {t.value[0]}")
    t.lexer.skip(1)

lexer = lex.lex()

import ply.yacc as yacc

precedence = (
    ('left', 'OR'),
    ('left', 'AND'),
    ('left', 'EQ', 'NE', 'LT', 'LE', 'GT', 'GE'),
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE'),
    ('right', 'NOT'),
    ('left', 'UMINUS'),  # Manejo -F
)

#Reglas aritmeticas

def p_expr_arimeticoSUMARESTA(p):
    '''expr : expr PLUS term
            | expr MINUS term'''
    
    p[0] = p[1] + p[3] + [p[2]] # transformamos a RPN 1+2 = 12+

def p_expr_term(p):
    '''expr : term'''
    p[0] = p[1]

def p_term_arimeticaMULTDIV(p):
    '''term : term TIMES factor
            | term DIVIDE factor'''
    p[0] = p[1] + p[3] + [p[2]] # transformamos a RPN 1*2 = 12*

def p_term_factor(p):
    '''term : factor'''
    p[0] = p[1]

def p_factor__expr(p):
    '''factor : LPAREN expr RPAREN'''
    p[0] = p[2]

def p_factor(p):
    '''factor : ID'''
    p[0] = [p[1]]

def p_factor_num(p):
    '''factor : NUM'''
    p[0] = [p[1]]

def p_factor_uminus(p):
    '''factor : MINUS factor %prec UMINUS'''
    p[0] = p[2] + ['-']

def p_bexpr_ORbterm(p):
    '''bexpr : OR bterm'''
    p[0] = p[1] + p[3] + [p[2]]

def p_bexpr_bterm(p):
    '''bexpr : bterm'''
    p[0] = p[1]

def p_bterm_ANDbfactor(p):
    '''bterm : AND bfactor'''
    p[0] = p[1] + p[3] + [p[2]]

def p_bterm_bfactor(p):
    '''bterm : bfactor'''
    p[0] = p[1]

def b_bfactor_LPARENbexprRPAREN(p):
    '''bfactor : LPAREN bexpr RPAREN'''
    p[0] = p[2]

def p_bfactor_rel(p):
    '''bfactor : rel'''
    p[0] = p[1]

def p_bfactor_boolit(p):
    '''bfactor : boolit'''
    p[0] = p[1]

def p_bfactor_NOTbfactor(p):
    '''bfactor : NOT bfactor'''
    p[0] = p[2] + ['!']

def p_bfactor_expr(p):
    '''bfactor : LPAREN bexpr RPAREN'''
    p[0] = p[2]

def p_bfactor_boolean(p):
    '''bfactor : TRUE
                | FALSE'''
    p[0] = [p[1].lower()]

def p_rel(p):
    '''rel : expr LT expr
           | expr LE expr
           | expr GT expr
           | expr GE expr
           | expr EQ expr
           | expr NE expr'''
    p[0] = p[1] + p[3] + [p[2]]  #lo guarda como expr expr y simbolo

def p_input_expr(p):
    '''input : expr
             | bexpr'''
    p[0] = p[1]

# Manejo de errores
def p_error(p):
    print(f"Error de sintaxis en {p.value}")


parser = yacc.yacc()

