"""

🩺 El Escenario:
Tenés el registro de la temperatura corporal (en grados Celsius) de 5 recién nacidos en la UCIN 🏥
al momento del ingreso. 
Necesitás calcular la temperatura promedio del grupo para el informe médico

"""
temperaturas = [36.5, 37.2, 35.8, 36.9, 37.5]

"""
tengo una lista de pacientes en neo con sus temperaturas. necesito tener el promedio
que es igual a la suma de todas las temperaturas divido por la cantidad de pacientes que tengo
"""
suma = 0 #! funciona como un acumulador 
for temp_neo in temperaturas:
    suma += temp_neo #! por eso acumula las temperaturas de los RN
    
print(suma / len(temperaturas))

"""
Acumulador inicializado en 0 antes del bucle. ✅
len() usado como función (no como método). ✅
print() afuera del bucle (sin sangría), para dar el informe final una sola vez. ✅


🧠 Metacognición: Las 4 fases en TU código
-----------------------------------------------------------------------------------------------------------
Fase                          | Dónde aparece en tu código
-----------------------------------------------------------------------------------------------------------
I. Descomposición 🧩          | Separaste el problema en dos: "sumar temperaturas" + "dividir por cantidad".

II. Reconocimiento de patrones| Identificaste que el acumulador `suma += x` es un patrón universal.

III. Abstracción 🎯           | Ignoraste qué bebé era cada temperatura; solo te importó el valor numérico.

IV. Diseño de algoritmos 📋   | Definiste la secuencia exacta: inicializar → recorrer → acumular → dividir.
-----------------------------------------------------------------------------------------------------------


"""