
#! Modificar
"""
Partiendo de nombres = ["Ana", "Luis", "Pedro"]:
Agregá "María" al final.
Insertá "Juan" en la posición 1. 
Eliminá "Pedro" por valor.
Mostrá la lista final.
"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------


nombres = ["Ana", "Luis", "Pedro"]
nombres.append("Maria") #! agrega al final de la lista
nombres.insert(1, "Juan") #* Insertar en una posición específica, no olvidar 0 1 2 3 ...posicion 1 !!!
nombres.remove("Pedro") #? elimina por valor conocido, es decir elemento de la lista conocido
print(f"La lista de nombres ahora es: {nombres}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
