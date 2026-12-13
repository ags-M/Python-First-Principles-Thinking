# ============================================================
#  EJERCICIO 32 - BUCLE FOR | NOVA 🤖
#  Nivel: 🔴 BREAK, CONTINUE Y CASOS ESPECIALES
# ============================================================
# ENUNCIADO:
# Buscar un número en una lista y detenerse cuando se encuentre (usar break).
# ============================================================

numeros = [4, 7, 2, 9, 15, 23, 8, 42, 5]
buscar = 23

# Tu código va aquí:
for i in numeros:
    if i == 23:
        break
    print(i, end=" -")
print()