
** LOGICA DE LA PROGRAMACION (TEORICA): **

Existe un principio matemático llamado el Teorema de la Programación Estructurada 
(Böhm-Jacopini), que demuestra que cualquier programa o algoritmo, por complejo 
que sea, puede construirse usando únicamente esos 3 pilares: Secuencia, Selección 
y Repetición.

El matiz importante (Nivel Experto):
Aunque con solo esos 3 pilares podés resolver cualquier problema, en la vida real 
los programas se vuelven gigantes. Si usáramos solo esos 3 pilares sin organización, 
el código sería un caos ilegible. Por eso, a esos 3 pilares base les agregamos 
capas de organización para manejar la complejidad mediante abstracción y modularidad.

# ==============================================================================
# NIVELES DE LA PROGRAMACIÓN
# ==============================================================================
| Nivel    | Concepto    | Para qué sirve            | Descripción Teórica               |
|----------|-------------|---------------------------|-----------------------------------|
| Básico   | 3 Pilares   | Lógica paso a paso        | Flujo de control secuencial       |
| Medio    | Funciones   | Agrupar bloques de código | Modularidad y reutilización       |
| Medio    | Estructuras | Organizar muchos datos    | Abstracción y modelado de datos   |
| Avanzado | Errores     | Prever fallos sin colapsar| Manejo de excepciones y robustez  |

Concepto clave:
Los 3 pilares constituyen la base sintáctica y lógica fundamental. Para construir 
sistemas complejos, es indispensable aplicar abstracción, organizando el código en 
módulos (Funciones) y modelando la información (Estructuras de Datos).
"""
"""
TABLA_PILARES =  logica de programacion:
_____________________________________________________________________________________________________________
| # | PILAR       | PREGUNTA           | EN PYTHON                | DEFINICIÓN TEÓRICA                      |
|---|-------------|--------------------|--------------------------|-----------------------------------------|
| 1 | Secuencia   |  ¿En qué orden?    | Sentencias una tras otra | Ejecución lineal de instrucciones.      |
| 2 | Seleccion   |  ¿Qué camino tomo? | if / elif / else         | Bifurcación del flujo según condición.  |
| 3 | Repeticion  |  ¿Hasta cuándo?    | while (después, for)     | Iteración mientras se cumpla condición. |
_____________________________________________________________________________________________________________

Regla de oro: la tabla de estado va ANTES del código. El código solo la traduce.
"""
"""
_____________________________________________________________________________________________________________
| CAPA       | PREGUNTA           | QUÉ ES                          | EJEMPLO TEÓRICO / SINTAXIS          |
|------------|--------------------|---------------------------------|-------------------------------------|
| Datos      | ¿Qué tengo?        | Variables y tipos               | contador = 0, acumulador = 0.0      |
| Condición  | ¿Qué comparo?      | Expresión que da True o False   | saldo < 100                         |
| Secuencia  | ¿En qué orden?     | Pasos uno tras otro             | leer(), sumar(), imprimir()         |
| Selección  | ¿Qué camino tomo?  | if / elif / else                | if saldo >= 100:                    |
| Repetición | ¿Hasta cuándo?     | while / for                     | while frase != "fin":               |
| Traceo     | ¿Cómo lo verifico? | Tabla de estado en papel        | una fila por iteración              |
_____________________________________________________________________________________________________________
"""
