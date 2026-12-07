# ============================================================
#  EJERCICIO 19 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:
# Dada una lista, crear una nueva lista solo con los números positivos.
# ============================================================

numeros = [-5, 3, -1, 0, 8, -10, 15, 4]
   
"""

descomposicion contar de la lista los numeros positivos es decir igual o mayor a cero
reconocimiento de patrones con for itero numero a numeroy busco los numeros positivos y uso sort
abstraccion solo ver los numeros positivos
diseño de algoritmo bucle for, condicional se numero es positivo agregar a la lista

"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

numeros = [-5, 3, -1, 0, 8, -10, 15, 4]
numeros.sort()

lista_positivos =  [] # Lista vacía, no un número

for numero in numeros:
    if numero >= 0:
        lista_positivos.append(numero)  # Agregar el número positivo

print(lista_positivos) 
#! print debe estar fuera del bucle; si se configura con indentacion el print dentro del for, 
#! le estás diciendo a Python: 
#* "Muéstrame el estado de la lista cada vez que revises un número". 
#* Por eso si pones al print identado ves la lista creciendo paso a paso en cada línea.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
