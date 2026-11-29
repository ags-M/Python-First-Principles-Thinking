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
    print(f"Número: {numero} → Suma acumulada: {suma}")
    
"""
================================================================================
SIMULACIÓN: Suma de números del 1 al 5
Ejemplo didáctico para entender el concepto de ACUMULADOR
================================================================================

CÓDIGO:
    suma = 0
    for numero in range(1, 6):
        suma += numero
        print(f"Número: {numero} → Suma acumulada: {suma}")

TABLA DE SIMULACIÓN:
====================
Vuelta | numero | suma antes | suma += numero | suma después
-------|--------|------------|----------------|--------------
  1    |   1    |     0      |    0 + 1       |      1
  2    |   2    |     1      |    1 + 2       |      3
  3    |   3    |     3      |    3 + 3       |      6
  4    |   4    |     6      |    6 + 4       |     10
  5    |   5    |    10      |   10 + 5       |     15

SALIDA EN PANTALLA:
Número: 1 → Suma acumulada: 1
Número: 2 → Suma acumulada: 3
Número: 3 → Suma acumulada: 6
Número: 4 → Suma acumulada: 10
Número: 5 → Suma acumulada: 15

✅ RESULTADO FINAL: 1 + 2 + 3 + 4 + 5 = 15

NOTA: Para sumar del 1 al 100, usás range(1, 101) y el resultado es 5050.
================================================================================
"""