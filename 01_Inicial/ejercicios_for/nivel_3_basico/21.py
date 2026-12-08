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

+----------------------+------------------------+--------------------------------------------+
| FORMA                | GENERA                 | POR QUÉ                                    |
+----------------------+------------------------+--------------------------------------------+
| range(6)             | 0, 1, 2, 3, 4, 5       | Un solo argumento = stop. Arranca en 0     |
|                      | (6 números)            | por defecto. Genera 6 valores.             |
+----------------------+------------------------+--------------------------------------------+
| range(1, 6)          | 1, 2, 3, 4, 5          | Dos argumentos = start, stop. El stop      |
|                      | (5 números)            | SIEMPRE es EXCLUSIVO (no se incluye).      |
|                      |                        | Por eso genera 5 valores, no 6.            |
+----------------------+------------------------+--------------------------------------------+

reconocimiento de patrones tengo un rango de 6, for * en range(1, 6)  debe tener un acumulador
suma "" vacio
abrastaccion solo imprime acumulando el * por cada vuelta
algoritmo uso de un bucle for con 5 iteraciones, y suma un asterisco por vuelta en el acumulador suma 
"""
suma = ""                          # Acumulador vacío al inicio
for i in range(1, 6):              # i toma valores: 1, 2, 3, 4, 5
    suma += "*"                    # En cada vuelta, agrego un "*"
    print(suma)                    # Imprimo el acumulador completo

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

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
La regla de oro: el segundo argumento (stop) nunca se incluye. 
Es una convención de Python (y de muchos lenguajes) que hace que:
len(lista) == range(len(lista))tenga sentido.

"""
# ============================================================
#  TRIÁNGULO INVERTIDO (de 5 a 1) | NOVA 🤖
# ============================================================

for filas in range(5, 0, -1):   # start=5, stop=0 (exclusivo), step=-1
    print("*" * filas)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------   