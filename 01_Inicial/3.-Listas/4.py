
"""
============================================================
  BLOQUE 3 — append() : agregar al final  (ej. 11 a 15)
============================================================
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
11. Creá una lista vacía `numeros`. Usá append() tres veces
    para agregar los valores 10, 20 y 30. Mostrá la lista final.
"""
numeros = []
numeros.append(10)
numeros.append(20)
numeros.append(30)
print(f"La lista final de numeros es: {numeros}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
12. Empezá con `frutas = ['manzana']`. Usá append() para
    agregarle, en orden: 'banana', 'pera', 'uva' y 'naranja'.
    Mostrá la lista final.
"""
frutas = ['manzana']
frutas.append('banana')
frutas.append('pera')
frutas.append('uva')
frutas.append('naranja')
print(f"La lista final es: {frutas}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
13. Creá una lista vacía `cuadrados`. Con un for que recorra
    range(1, 6), agregá con append() el cuadrado de cada número.
    Mostrá la lista al final.
"""
cuadrados = []
for i in range(1, 6): #! 1, 2, 3, 4, 5
    cuadrados.append(i ** 2)
print(f"Los cuadrados de cada numero son: {cuadrados} ")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
14. Empezá con `letras = ['a', 'b', 'c']`. Usá append() para
    agregarle la letra 'd', luego la 'e', luego la 'f'.
    Mostrá la lista después de cada append().
"""
letras = ['a', 'b', 'c']
letras.append('d')
letras.append('e')
letras.append('f')
print(f"La lista después de cada append()), es: {letras}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
15. Creá una lista vacía `pares`. Con un for que recorra
    range(2, 21, 2), agregá con append() cada número par.
    Mostrá la lista final.
"""
pares = []
for par in range(2, 21, 2):
    pares.append(par)
print(f"La lista final de pares es: {pares}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
