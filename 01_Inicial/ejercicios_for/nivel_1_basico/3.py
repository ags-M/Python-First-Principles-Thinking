# ============================================================
#  EJERCICIO 03 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Imprimir los números impares del 1 al 19.
# ============================================================

# Tu código va aquí:

for n_impar in range(1, 20):
    if n_impar % 3 == 0:
        print(n_impar)

"""
El bucle for toma la variable i en el rango de 1 al 51, escribimos 21 por que simpre cuenta desde 0 
y entonces el valor es de n - 1, siendo 51 asi llega al 50. Se pratica el modulo o resto de 2 igual
a cero, es decir los numeros pares son los que se imprimen, por ello print(i).


"""