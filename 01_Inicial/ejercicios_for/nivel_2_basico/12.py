# ============================================================
#  EJERCICIO 12 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:
# Dada una lista de números, imprimir solo los mayores a 10.
# ============================================================

numeros = [5, 12, 8, 20, 3, 15, 7, 25]

for numero in numeros:
    if numero > 10:
        print(numero)
"""
traceo
iteracion     numero         condicion      resultado
1               5           5 > 10 falso, no lo imprime
2              12          12 > 10 true, lo imprime
3               8           8 > 10 falso, no lo imprime
4              20          20 > 10 true, lo imprime
5               3           3 > 10 falso, no lo imprime
6              15          15 > 10 true, lo imprime
7               7           7 > 10 falso, no lo imprime 
8              25          25 > 10 true, lo imprime

salida por el print es: 12, 20, 15, 25
"""
# 🧠#*Concepto clave que se denomina: FILTRO
#* se llama filtrar una lista: recorrer una colección y quedarse solo con los elementos 
#* que cumplen una condición.
#______________________________________________________________________________________

#! Se podria ordenar los numeros de la salida de menor a mayor ?
