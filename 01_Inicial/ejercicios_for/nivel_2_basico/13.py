# ============================================================
#  EJERCICIO 13 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:
# Contar cuántas vocales tiene la palabra "extraordinario".
# ============================================================

palabra = "extraordinario"
contador = 0

for letra in palabra:
    if letra in "aeiou":
        contador += 1
print(f"la palabra {palabra} tiene {contador} vocales 🤖 pip ⭐ ⭐ ⭐ ⭐ ⭐ ⭐ ⭐")
