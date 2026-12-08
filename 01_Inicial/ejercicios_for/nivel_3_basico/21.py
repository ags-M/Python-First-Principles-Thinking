# ============================================================
#  EJERCICIO 21 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟠 BUCLES ANIDADOS Y PATRONES
# ============================================================
# ENUNCIADO:
# Imprimir un triángulo rectángulo de asteriscos de 5 filas.
# Salida esperada:
# *
# **
# ***
# ****
# *****
# ============================================================
"""
descomposicion debo imprimir un asterisco y por cada iteracion agrego otro y asi ...
reconocimiento de patrones tengo un rango de 5, for * en range(6) por que se produce n-1, debe 
tener un acumulador suma "" vacio
abrastaccion solo imprime acumulando el * por cada vuelta
algoritmo uso de un bucle for con 5 iteraciones, y suma  
"""

suma = ""                          # Acumulador vacío al inicio
for i in range(1, 6):              # i toma valores: 1, 2, 3, 4, 5
    suma += "*"                    # En cada vuelta, agrego un "*"
    print(suma)                    # Imprimo el acumulador completo
"""
+--------------------------+----------------------------------------------------+
| LÍNEA                    | QUÉ HACE                                           |
+--------------------------+----------------------------------------------------+
| suma = ""                | Inicializa el acumulador como cadena VACÍA.        |
|                          | Si pusieras "*", la primera fila tendría 2 *.      |
+--------------------------+----------------------------------------------------+
| for i in range(1, 6):    | range(1, 6) genera los números 1, 2, 3, 4, 5.      |
|                          | 'i' es la variable que cambia en cada vuelta.      |
|                          | El 6 NO se incluye (rango semiabierto).            |
+--------------------------+----------------------------------------------------+
|     suma += "*"          | Equivale a: suma = suma + "*".                     |
|                          | Vuelta 1: "" + "*" → "*"                           |
|                          | Vuelta 2: "*" + "*" → "**"                         |
|                          | Vuelta 3: "**" + "*" → "***"  ...y así.            |
+--------------------------+----------------------------------------------------+
|     print(suma)          | Imprime el ESTADO ACTUAL del acumulador.           |
|                          | Como está DENTRO del for, se ejecuta en cada       |
|                          | vuelta, mostrando el triángulo creciendo.          |
+--------------------------+----------------------------------------------------+
"""
suma = ""                          # Acumulador vacío al inicio
for i in range(6, 1, -1):              # i toma valores: 1, 2, 3, 4, 5
    suma -= "*"                    # En cada vuelta, agrego un "*"
    print(suma) 
