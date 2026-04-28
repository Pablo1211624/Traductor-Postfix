Pablo Javier Gónzalez Pérez - 1211624
Andrea Sofía Miranda Abrego – 1065824
Curso: compiladores - Laboratorio #3
TRADUCTOR DE EXPRESIONES

 Funcionalidad del programa
¿Qué hace puede hacer ahorita el proyecto? Actualmente, el proyecto es un traductor que procesa expresiones en notación infija. Como tal, es capaz de hacer lo siguiente:
•	Leer tokens: identificadores, números enteros, operadores aritméticos, lógicos, relacionales y de true/false.
•	Reconoce: IDs, números, operadores, booleanos, etc. Si encuentra algo inválido, solo lo reporta y sigue.
•	Parsea la expresión Y la transforma a RPN directamente mientras analiza.
•	Utiliza una gramática que sigue la jerarquía de operaciones respecto al manejo de sumas, restas, multiplicaciones, divisiones y operador unario negativo. Soporta paréntesis.
•	Posee una procedencia hecha para evitar ambigüedades. 
•	Soporta expresiones booleanas.
•	Genera rpn.
•	Genera ast en formato Graphviz dot.
•	Interfaz gráfica en tkinter que carga archivos .txt y permite ver los resultados en consola. (La interfaz está tomada del proyecto de minilang).
•	Con el botón “ver AST” se puede visualizar el árbol. Se abre directamente el navegador.
•	El manejo de errores se implementó para la interfaz grafica con excepciones (t_error y p_error).

Instrucciones:
•	Ejecutar el archivo principal (el py).
•	Cargar el archivo (se adjuntan 6 pruebas)-
•	Presionar analizar.
•	Al analizar se genera un archivo dot que se puede abrir presionando “ver AST”. De la misma manera se guardan en la carpeta de salidas.

Casos:
•	a + b * (c - 2)
•	-(x + 3) * y
•	!(p && q) || r
•	(x + 2) * 3 >= y – 1
•	!!(x > y)
•	6 + ( 9 * 4
