# ============================================================
#  EJERCICIO 14 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:
# Dada una lista de nombres, imprimir los que empiezan con "A".
# ============================================================
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

nombres = ["Ana", "Bruno", "Alejandro", "Carla", "Agustina", "Diego", "Ariel" ]

for nombre in nombres:
    if nombre.startswith("A"):
        print(f"Los nombres que empiezan con A son: {nombre}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# ============================================================
#  EJERCICIO 14 - BUCLE FOR | NOVA 🤖 🚀 Siguiente Reto (Integrando todo)
#  Nivel: 🟡 Vamos a combinar el contador con el filtrar.
# ============================================================
# ENUNCIADO:
# Escribir un código que recorra la lista de frutas, cuente cuántas 
# empiezan con la letra "c" (sin importar si es mayúscula o minúscula), 
# y al final del bucle imprima el total..
# ============================================================

frutas = ["manzana", "banana", "cereza", "Ciruela", "caquis", "Castañas"]
contador = 0

for fruta in frutas:
    if fruta.lower().startswith("c"):
        # *Estas dos líneas están "adentro" del if (8 espacios)
        print(f"Las frutas que comienzan por c: {fruta}")
        contador += 1 

#? Esta línea está "afuera" del for (0 espacios), se ejecuta al final
print(f"La cantidad de frutas con 'c' es de: {contador}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------









#--------------------------------------------
print("-" * 50)
#--------------------------------------------