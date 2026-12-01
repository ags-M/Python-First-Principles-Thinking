# ============================================================
#  EJERCICIO 08 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Imprimir la tabla de multiplicar del 7 (7x1, 7x2, ... 7x10).
# ============================================================
"""

================================================================================
TABLA DE MULTIPLICAR DEL 7 - SALIDA ESPERADA
================================================================================

7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
7 x 10 = 70

================================================================================
ANÁLISIS:
- Son 10 líneas (una por cada multiplicador del 1 al 10)
- En cada línea aparecen 3 cosas:
    1. El número fijo: 7
    2. El multiplicador: 1, 2, 3, ... 10 (este es el que VARÍA)
    3. El resultado: 7 × multiplicador
- se necesita UN bucle for que recorra los multiplicadores del 1 al 10
================================================================================
"""
#! esl multiplicador es " i "

for i in range(1,11):
    print(f"tabla: 7 X {i} = {7 * i}")

   