# ============================================================
#  EJERCICIO 06 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Calcular la suma de los números del 1 al 5.
# ============================================================

# Tu código va aquí:

"""
🧩 Para realizar el ejercicio se ven las 3 piezas que se necesitan:

"""
#* 1.- un acumulador----> variable que guarda la suma parcial ---> suma =0
#* 2.- Bucle for 
#* 3.- la variable suma interna que funciona en cada ciclo del bucle for ---> suma += numero

"""
-------------------------------------------------------------------------------------------
A tener en cuenta range(inicio, fin, paso) NO incluye el fin, por que cuenta desde cero y entonces hace n - 1
de alli que se le suma al rango fin uno
-------------------------------------------------------------------------------------------
"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

suma = 0
for numero in range(1, 6):
    suma += numero #!← solo esto adentro del bucle for
    print(f"Número: {numero}Suma acumulada: {suma}") #* CON SANGRIA asi esta dentro del bucle for

#--------------------------------------------
print("-" * 50)
#--------------------------------------------


suma = 0
for numero in range(1, 6):
    suma += numero #!← solo esto adentro del bucle for
print(f"Suma total: {suma}") #* SIN SANGRIA asi esta fuera del bucle for

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

"""

================================================================================
ACUMULADOR: ¿print DENTRO o FUERA del for?
Ejemplo con números del 1 al 5
================================================================================

VERSIÓN A: print DENTRO del for (muestra cada paso)
---------------------------------------------------
    suma = 0
    for numero in range(1, 6):
        suma += numero
        print(f"Número: {numero} → Suma acumulada: {suma}")   # ← con sangría

SALIDA A:
    Número: 1 → Suma acumulada: 1
    Número: 2 → Suma acumulada: 3
    Número: 3 → Suma acumulada: 6
    Número: 4 → Suma acumulada: 10
    Número: 5 → Suma acumulada: 15


VERSIÓN B: print FUERA del for (muestra solo el total)
------------------------------------------------------
    suma = 0
    for numero in range(1, 6):
        suma += numero                                       # ← solo esto adentro
    print(f"Suma total: {suma}")                             # ← SIN sangría

SALIDA B:
    Suma total: 15

================================================================================
TRACEO DE LA VERSIÓN B (el acumulador igual trabaja en cada vuelta)
================================================================================
Vuelta | numero | suma antes | suma += numero | suma después | ¿imprime?
-------|--------|------------|----------------|--------------|-----------
  1    |   1    |     0      |     0 + 1      |      1       | No
  2    |   2    |     1      |     1 + 2      |      3       | No
  3    |   3    |     3      |     3 + 3      |      6       | No
  4    |   4    |     6      |     6 + 4      |     10       | No
  5    |   5    |    10      |    10 + 5      |     15       | No
  fin  |   —    |     —      |  sale del for  |     15       | SÍ → "Suma total: 15"

CLAVE: el acumulador suma en TODAS las vueltas igual.
       Lo único que cambia es CUÁNDO mostrás el resultado.
================================================================================
"""
