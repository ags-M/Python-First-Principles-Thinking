# ============================================================
#  EJERCICIO 06 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Calcular la suma de los números del 1 al 5.
# ============================================================

# Tu código va aquí:

"""
🧩 Las 3 piezas que se necesitan

1.- un acumulador----> variable que guarda la suma parcial ---> suma =0
2.- Bucle for 
3.- la variable suma interna que funciona en cada ciclo del bucle for ---> suma += numero

-------------------------------------------------------------------------------------------
A tener en cuenta range(inicio, fin) NO incluye el fin, por que cuenta desde cero y entonces hace n - 1
-------------------------------------------------------------------------------------------
"""
suma = 0
for numero in range(1, 6):
    suma += numero
    print(f"La suma de los numeros 1 al 5 da por resultado {suma}")

