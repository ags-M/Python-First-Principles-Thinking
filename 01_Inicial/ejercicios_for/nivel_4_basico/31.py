# ============================================================
#  EJERCICIO 31 - BUCLE FOR | NOVA 🤖
#  Nivel: 🔴 BREAK, CONTINUE Y CASOS ESPECIALES
# ============================================================
# ENUNCIADO:
# Imprimir números del 1 al 20, pero saltar los múltiplos de 3 (usar continue).
# ============================================================

# Tu código va aquí:
"""
┌─────────────────────────────────────────────┐
│ PROBLEMA: Imprimir 1 al 20                  │
│         Saltar múltiplos de 3               │
├─────────────────────────────────────────────┤
│ Recorrer números 1 a 20                     │
│ Si es múltiplo de 3 → saltar (continue)     │
│ Si no → imprimir                            │
│                                             │
│ Múltiplos de 3 a saltar:                    │
│ 3, 6, 9, 12, 15, 18                         │
└─────────────────────────────────────────────┘

"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# Imprimir números del 1 al 20, pero saltar los múltiplos de 3

for i in range(1, 21):
    if i % 3 == 0:
        continue          #* Salta los múltiplos de 3
    print(i, end=" - ")     #! Imprime con espacio - espacio (no salto de línea)
print() #? este imprime un salto de linea
#--------------------------------------------
print("-" * 50)
#--------------------------------------------









