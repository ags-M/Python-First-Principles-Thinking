#__________________________________________________________

#!🔢 Indexado: acceder a un elemento:
"""
Cada elemento tiene un índice que empieza en 0.
"""
frutas = ["manzana", "banana", "pera", "uva"]

print(frutas[0])   # "manzana"  (primer elemento)
print(frutas[2])   # "pera"     (tercer elemento)

# Índices negativos: cuentan desde el final
print(frutas[-1])  # "uva"      (último elemento)
print(frutas[-2])  # "pera"     (penúltimo)

#__________________________________________________________

#! 🛠️ Métodos más usados:

lista = [10, 20, 30]

# Agregar al final
lista.append(40)          # [10, 20, 30, 40]

# Insertar en una posición específica
lista.insert(1, 15)       # [10, 15, 20, 30, 40]

# Eliminar por valor (borra la PRIMERA coincidencia)
lista.remove(15)          # [10, 20, 30, 40]

# Eliminar por índice y devolver el valor
x = lista.pop(2)          # x = 30, lista = [10, 20, 40]

# Eliminar el último elemento
lista.pop()               # lista = [10, 20]

# Ordenar (modifica la lista original)
lista = [3, 1, 4, 1, 5]
lista.sort()              # [1, 1, 3, 4, 5]
lista.sort(reverse=True)  # [5, 4, 3, 1, 1]

# Invertir
lista.reverse()           # invierte el orden actual

# Longitud
len(lista)                # cantidad de elementos

#_________________________________________________________________


#! 🔄 Recorrer una lista con for:

colores = ["rojo", "verde", "azul"]

# Forma 1: recorrer los elementos
for c in colores:
    print(c)

# Forma 2: recorrer con índice
for i in range(len(colores)):
    print(i, colores[i])

# Forma 3 (la más pythonic): enumerate
for i, c in enumerate(colores):
    print(i, c)


"""
A continuación se realizarán:

============================================================
  EJERCICIOS DE LISTAS — COMPLETO (65 ejercicios)
  
  Estructura:

    - 5 ejercicios de indexado (acceso a elementos)
    - 5 ejercicios de slicing (sublistas)
    - 5 ejercicios por cada método: append, insert, remove,
      pop, sort, reverse, len, sorted = 40 ejercicios
    - 15 ejercicios de recorrido con for

    - TOTAL: 65 ejercicios
  
============================================================
"""