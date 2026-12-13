
## 🐍 LOGICA DE LA PROGRAMACION (TEÓRICA):

1. INTRODUCCIÓN
------------------------------------------------------------------------------
La lógica de programación es la disciplina que enseña a pensar de forma ordenada para resolver problemas mediante instrucciones que una computadora puede ejecutar. No se trata de aprender un lenguaje específico (Python, JavaScript, C), sino de aprender a estructurar el pensamiento antes de escribir una sola línea de código.

Todo programa, sin importar su complejidad, se construye sobre una base matemática sólida demostrada por el Teorema de Böhm-Jacopini (1966), que establece que cualquier algoritmo puede expresarse usando únicamente tres estructuras de control: Secuencia, Selección y Repetición.


2. LOS TRES PILARES FUNDAMENTALES
------------------------------------------------------------------------------
Estos tres pilares son el alfabeto con el que se escribe cualquier programa.

  • SECUENCIA:
    Las instrucciones se ejecutan una detrás de otra, en el orden en que
    están escritas. Es el flujo natural y por defecto de cualquier programa.

  • SELECCIÓN:
    Permite tomar decisiones. Según el resultado de una condición (verdadero
    o falso), el programa sigue un camino u otro. Se implementa con if,
    elif y else.

  • REPETICIÓN:
    Permite ejecutar un bloque de instrucciones varias veces mientras se
    cumpla una condición. Se implementa con while y for.

Estas tres estructuras son suficientes para resolver cualquier problema computable. Son universales y están presentes en todos los lenguajes.


3. POR QUÉ LOS PILARES NO BASTAN SOLOS?
------------------------------------------------------------------------------
Aunque los tres pilares son teóricamente suficientes, en la práctica los
programas crecen rápidamente en tamaño y complejidad. Si escribiéramos todo
como una secuencia lineal gigante, el código se volvería ilegible, difícil
de mantener y propenso a errores.

Por eso, sobre los tres pilares se construyen capas adicionales de
organización:

  • FUNCIONES (Modularidad):
    Agrupan bloques de código con un propósito específico, permitiendo
    reutilizarlos y nombrarlos. Transforman instrucciones sueltas en
    acciones con significado.

  • ESTRUCTURAS DE DATOS (Abstracción):
    Organizan la información de forma lógica (listas, diccionarios, objetos)
    para que los datos reflejen la realidad del problema que se está
    resolviendo.

  • MANEJO DE ERRORES (Robustez):
    Anticipa fallos y permite que el programa responda a ellos sin colapsar,
    usando mecanismos como try/except.

Estas capas no reemplazan los pilares: los utilizan internamente para
construir sistemas más grandes y comprensibles.


4. METODOLOGÍA DE RESOLUCIÓN DE PROBLEMAS
------------------------------------------------------------------------------
Escribir código es el último paso, no el primero. El orden correcto es:

  Paso 1 - Entender el problema:
    Identificar qué datos de entrada tengo, qué resultado espero y qué
    reglas debo cumplir.

  Paso 2 - Diseñar el algoritmo:
    Definir los pasos lógicos en lenguaje natural o pseudocódigo, usando
    los tres pilares.

  Paso 3 - Construir la tabla de estado:
    Antes de tocar el teclado, simular el algoritmo en papel, registrando
    el valor de cada variable en cada paso. Esto detecta errores de lógica
    antes de que se conviertan en errores de código.

  Paso 4 - Traducir a código:
    Recién aquí se escribe el programa en Python (u otro lenguaje),
    traduciendo fielmente la tabla de estado.

  Paso 5 - Verificar y depurar:
    Ejecutar el código y comparar los resultados con la tabla de estado
    original.


5. LAS SEIS CAPAS DEL PENSAMIENTO COMPUTACIONAL
------------------------------------------------------------------------------
Todo programa puede analizarse identificando estas seis capas:

  1. Datos:       ¿Qué información manejo? (variables y tipos)
  2. Condición:   ¿Qué estoy comparando? (expresiones booleanas)
  3. Secuencia:   ¿En qué orden ejecuto? (flujo lineal)
  4. Selección:   ¿Qué camino elijo? (if / elif / else)
  5. Repetición:  ¿Cuántas veces itero? (while / for)
  6. Traceo:      ¿Cómo verifico que funciona? (tabla de estado)


6. CONCLUSIÓN
------------------------------------------------------------------------------
La lógica de programación no es memorizar sintaxis: es aprender a descomponer
problemas complejos en pasos simples, tomar decisiones basadas en condiciones
y repetir procesos hasta alcanzar un resultado. Los tres pilares (Secuencia,
Selección, Repetición) son la base inamovible; las capas superiores
(Funciones, Estructuras, Manejo de errores) son herramientas para escalar
esa base a sistemas del mundo real.

Programar bien es pensar bien. El código es solo la consecuencia visible de
un proceso mental ordenado.

==============================================================================
"""







Existe un principio matemático llamado el Teorema de la Programación Estructurada 
(Böhm-Jacopini), que demuestra que cualquier programa o algoritmo, por complejo 
que sea, puede construirse usando únicamente esos 3 pilares: Secuencia, Selección 
y Repetición.

El matiz importante (Nivel Experto):
Aunque con solo esos 3 pilares podés resolver cualquier problema, en la vida real 
los programas se vuelven gigantes. Si usáramos solo esos 3 pilares sin organización, 
el código sería un caos ilegible. Por eso, a esos 3 pilares base les agregamos 
capas de organización para manejar la complejidad mediante abstracción y modularidad.

# ===========================
# 📂 NIVELES DE LA PROGRAMACIÓN
# ===========================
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

