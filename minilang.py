import ply.lex as lex
import ply.yacc as yacc
import tkinter as tk
from tkinter import filedialog
import os
import webbrowser
import urllib.parse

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
t_LE = r'<='
t_GE = r'>='
t_EQ = r'=='
t_NE = r'!='
t_LT = r'<'
t_GT = r'>'
def t_TRUE(t):
    r'true'
    return t
def t_FALSE(t):
    r'false'
    return t
t_ID = r'[a-zA-Z_][a-zA-Z0-9_]*'
t_NUM = r'[0-9]+'

#ignorar saltos de espacio
t_ignore = ' \t'

def t_error(t):
    mensaje = f"Caracter invalido: {t.value[0]}"
    t.lexer.skip(1)
    raise Exception(mensaje)

lexer = lex.lex()

import ply.yacc as yacc

start = 'input'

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
    
    rpn=p[1]['rpn'] + p[3]['rpn'] +[p[2]]
    ast=Nodo(p[2], hijos=[p[1]['ast'], p[3]['ast']])
    p[0] ={'rpn':rpn,'ast':ast}

def p_expr_term(p):
    '''expr : term'''
    p[0] = p[1]

def p_term_arimeticaMULTDIV(p):
    '''term : term TIMES factor
            | term DIVIDE factor'''
    rpn = p[1]['rpn'] + p[3]['rpn'] + [p[2]]
    ast = Nodo(p[2], hijos=[p[1]['ast'], p[3]['ast']])
    p[0] = {'rpn': rpn, 'ast': ast}

def p_term_factor(p):
    '''term : factor'''
    p[0] = p[1]

def p_factor__expr(p):
    '''factor : LPAREN expr RPAREN'''
    p[0] = p[2]

def p_factor(p):
    '''factor : ID'''
    p[0] = {'rpn': [p[1]], 'ast':Nodo(p[1])}

def p_factor_num(p):
    '''factor : NUM'''
    p[0] = {'rpn': [p[1]], 'ast': Nodo(p[1])}

def p_factor_uminus(p):
    '''factor : MINUS factor %prec UMINUS'''

    rpn = p[2]['rpn'] + ['-']
    ast = Nodo('-', hijos=[p[2]['ast']])
    p[0] = {'rpn': rpn,'ast':ast}

def p_bexpr_ORbterm(p):
    '''bexpr : bexpr OR bterm'''
    rpn = p[1]['rpn'] + p[3]['rpn'] + ['||']
    ast = Nodo('||', hijos=[p[1]['ast'], p[3]['ast']])
    p[0] = {'rpn': rpn, 'ast': ast}

def p_bexpr_bterm(p):
    '''bexpr : bterm'''
    p[0] = p[1]

def p_bterm_ANDbfactor(p):
    '''bterm : bterm AND bfactor'''
    rpn = p[1]['rpn'] + p[3]['rpn'] + [p[2]]
    ast = Nodo(p[2], hijos=[p[1]['ast'], p[3]['ast']])
    p[0] = {'rpn': rpn, 'ast': ast}

def p_bterm_bfactor(p):
    '''bterm : bfactor'''
    p[0] = p[1]

def p_bfactor_LPARENbexprRPAREN(p):
    '''bfactor : LPAREN bexpr RPAREN'''
    p[0] = p[2]

def p_bfactor_rel(p):
    '''bfactor : rel'''
    p[0] = p[1]

def p_bfactor_expr_simple(p):
    '''bfactor : expr'''
    p[0] = p[1]

def p_bfactor_boolit(p):
    '''bfactor : boolit'''
    p[0] = p[1]

def p_bfactor_NOTbfactor(p):
    '''bfactor : NOT bfactor'''
    rpn = p[2]['rpn'] + ['!']
    ast = Nodo('!', hijos=[p[2]['ast']])
    p[0] = {'rpn': rpn, 'ast': ast}

def p_bfactor_boolean(p):
    '''bfactor : TRUE
                | FALSE'''
    p[0] = {'rpn': [p[1].lower()], 'ast': Nodo(p[1].lower())}

def p_boolit(p):
    '''boolit : TRUE
              | FALSE'''
    p[0] = {'rpn': [p[1].lower()], 'ast': Nodo(p[1].lower())}

def p_rel(p):
    '''rel : expr LT expr
           | expr LE expr
           | expr GT expr
           | expr GE expr
           | expr EQ expr
           | expr NE expr'''
    rpn = p[1]['rpn'] + p[3]['rpn'] + [p[2]]
    ast = Nodo(p[2], hijos=[p[1]['ast'], p[3]['ast']])
    p[0] = {'rpn': rpn, 'ast': ast}

def p_input_expr(p):
    '''input : bexpr'''
    p[0] = p[1]

# Manejo de errores
def p_error(p):
    if p:
        raise Exception(f"Error de sintaxis en el token '{p.value}'")
    else:
        raise Exception("Error de sintaxis: Expresión incompleta o inesperada")
parser = yacc.yacc()

class Nodo:
    def __init__(self, valor, hijos=None):
        self.valor=valor
        self.hijos =hijos if hijos else []

    def exportar_dot(self, contador):
        id_padre = contador[0]
        cuerpo = f'  n{id_padre} [label="{self.valor}"];\n'
        for hijo in self.hijos:
            contador[0] += 1
            id_hijo = contador[0]
            cuerpo += f'  n{id_padre} -> n{id_hijo};\n'
            cuerpo += hijo.exportar_dot(contador)
        return cuerpo

class interfazGrafica:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Laboratorio #3 - Compiladores")
        self.root.geometry("926x700")
        self.root.configure(bg="#201F1F")

        self.archivoActual = None
        self.ultimo_dot = ""
        self.FONDO = "#201F1F"
        self.BarraLAT = "#252526"
        self.BarraOPCIONES = "#343333"

        # Barra lateral de opciones
        self.barraOpc = tk.Frame(self.root, bg=self.BarraOPCIONES, width=50)
        self.barraOpc.pack(side="left", fill="y")
        tk.Button(self.barraOpc, text="archivos", bg=self.BarraOPCIONES, fg="white", relief="flat", command=self.abrirArchivo).pack(pady=10, fill="x")
        tk.Button(self.barraOpc, text="analizar", bg=self.BarraOPCIONES, fg="#5efff2", relief="flat", command=self.analizar).pack(pady=10, fill="x")

        tk.Button(self.barraOpc, text="ver AST", bg=self.BarraOPCIONES, fg="#ffaa00", relief="flat", command=self.verArbol).pack(pady=10, fill="x")
        # Explorador
        self.barraL = tk.Frame(self.root, bg=self.BarraLAT, width=140)
        self.barraL.pack(side="left", fill="y")
        self.barraL.pack_propagate(False)
        tk.Label(self.barraL, text="EXPLORER", bg=self.BarraLAT, fg="#cccccc", font=("Consolas", 9, "bold")).pack(pady=10)
        self.archivoMuestra = tk.Label(self.barraL, text=" ", bg=self.BarraLAT, fg="#858585", font=("Consolas", 9))
        self.archivoMuestra.pack()

        # Cuadro de edición y Consola
        self.cuadroTexto = tk.Frame(self.root, bg=self.FONDO)
        self.cuadroTexto.pack(side="right", expand=True, fill="both")
        
        self.editor = tk.Text(self.cuadroTexto, bg=self.FONDO, fg="#e3dada", insertbackground="white", relief="flat", font=("Consolas", 11), padx=10, pady=10)
        self.editor.pack(expand=True, fill="both")

        self.consola = tk.Text(self.cuadroTexto, bg="#111111", fg="#fffb00", height=12, relief="flat", font=("Consolas", 10), padx=10, pady=10)
        self.consola.pack(side="bottom", fill="x")

        self.log("Cargue un archivo para analizar la expresion")
        self.root.mainloop()

    def log(self, mensaje, error=False):
        self.consola.config(state=tk.NORMAL)
        tag = "error" if error else "info"
        self.consola.insert(tk.END, f"> {mensaje}\n", tag)
        self.consola.tag_config("error", foreground="#ff5555") 
        self.consola.config(state=tk.DISABLED)
        self.consola.see(tk.END)

    def abrirArchivo(self):
        filepath = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if filepath:
            with open(filepath, 'r', encoding='utf-8') as f:
                self.editor.delete(1.0, tk.END)
                self.editor.insert(1.0, f.read())
            self.archivoActual = filepath
            self.archivoMuestra.config(text=os.path.basename(filepath), fg="#e5e9ee")

    def analizar(self):
        codigo = self.editor.get(1.0, tk.END).strip()
        if not codigo:return
        
        self.consola.config(state=tk.NORMAL)
        self.consola.delete(1.0, tk.END)
        self.consola.config(state=tk.DISABLED)
        if not os.path.exists("salidas"): 
            os.makedirs("salidas")
        lineas = codigo.split('\n')
        for i, linea in enumerate(lineas):
            if not linea.strip(): continue
            try:
                res = parser.parse(linea, lexer=lexer)
                if res:
                    rpn_str = ' '.join(res['rpn'])
                    self.log(f"LÍNEA {i+1} OK")
                    self.log(f"  POSTFIJA:{rpn_str}") 
                    self.ultimo_dot = "digraph AST {\n" + res['ast'].exportar_dot([0]) + "}"
                    n = 1
                    while os.path.exists(f"salidas/ast_{n}.dot"):
                        n += 1
                    nombre_archivo = f"salidas/ast_{n}.dot"
                    with open(nombre_archivo, "w") as f:
                        f.write(self.ultimo_dot)
                    self.log(f"  AST: Guardado en {nombre_archivo}\n")
            except Exception as e:
                self.log(f"ERROR en línea {i+1}: {e}", error=True)

    def verArbol(self):
            if not self.ultimo_dot:
                self.log("Para generar un arbol primero se debe analizar una expresion")
                return
            url_encoded_dot = urllib.parse.quote(self.ultimo_dot)
            url = f"https://dreampuf.github.io/GraphvizOnline/#{url_encoded_dot}"
            self.log("Mostrando arbol")
            webbrowser.open(url)

if __name__ == "__main__":
    interfazGrafica()
