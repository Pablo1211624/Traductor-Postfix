#Qué hace puede hacer ahorita el proyecto

Básicamente puede:

Leer tokens
Parsea la expresión
Y la transforma a RPN directamente mientras analiza:
Qué ya está hecho
Léxico
Ya reconoce todo: IDs, números, operadores, booleanos, etc.
Si encuentra algo inválido, solo lo reporta y sigue

Ya parsea bien:
Aritmética
Booleanos
Relacionales
Tiene precedencia correcta 
Maneja paréntesis y operadores unarios

RPN
Ya está funcionando
Cada regla construye el resultado en postfijo
No hay que rehacer nada aquí

Qué falta (esto es lo que te toca)
Semántico

Ahorita el parser acepta cosas que no tienen sentido, tipo mezclar booleanos con números.



Qué tienes que implementar
✔ Tipos
Detectar si algo es int o bool
✔ Validaciones
No permitir operaciones inválidas entre tipos
Cada operador solo debe aceptar lo que le corresponde
✔ Propagar tipos
Cada regla no solo devuelve RPN, también el tipo del resultado
✔ Errores semánticos
Mostrar errores cuando algo no tiene sentido
Pero sin romper todo el programa