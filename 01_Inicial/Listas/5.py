"""
============================================================
  BLOQUE 2 — Slicing: obtener sublistas  (ej. 6 a 10)
============================================================

6. Dada `letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g']`,
   obtené con slicing la sublista ['b', 'c', 'd'] (índices
   1, 2 y 3). Mostrá el resultado.

7. Con la misma lista `letras`, obtené:
   a) Los primeros 3 elementos.
   b) Los últimos 3 elementos.
   c) Todos los elementos excepto el primero y el último.

8. Dada `nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`, obtené
   con slicing:
   a) Los elementos de índice par (0, 2, 4, 6, 8).
   b) Los elementos de índice impar (1, 3, 5, 7, 9).
   c) La lista completa invertida.

9. Dada `temps = [36.5, 37.0, 36.8, 37.2, 36.9, 37.1, 36.7]`,
   obtené con slicing las primeras 4 temperaturas y las
   últimas 3. Guardá cada resultado en una variable distinta
   y mostrá ambas.

10. Dada `palabras = ['hola', 'mundo', 'desde', 'python',
    'con', 'listas']`, obtené con slicing:
    a) Las primeras 2 palabras.
    b) Las palabras desde 'desde' hasta el final.
    c) La lista invertida.

"""
"""
============================================================
  BLOQUE 3 — append() : agregar al final  (ej. 11 a 15)
============================================================

11. Creá una lista vacía `numeros`. Usá append() tres veces
    para agregar los valores 10, 20 y 30. Mostrá la lista final.

12. Empezá con `frutas = ['manzana']`. Usá append() para
    agregarle, en orden: 'banana', 'pera', 'uva' y 'naranja'.
    Mostrá la lista final.

13. Creá una lista vacía `cuadrados`. Con un for que recorra
    range(1, 6), agregá con append() el cuadrado de cada número.
    Mostrá la lista al final.

14. Empezá con `letras = ['a', 'b', 'c']`. Usá append() para
    agregarle la letra 'd', luego la 'e', luego la 'f'.
    Mostrá la lista después de cada append().

15. Creá una lista vacía `pares`. Con un for que recorra
    range(2, 21, 2), agregá con append() cada número par.
    Mostrá la lista final.

"""
"""
============================================================
  BLOQUE 4 — insert() : insertar en una posición  (ej. 16 a 20)
============================================================

16. Dada `nombres = ['Ana', 'Pedro', 'Luis']`, usá insert()
    para agregar 'María' en la posición 1. Mostrá la lista.

17. Dada `numeros = [10, 30, 50]`, usá insert() para agregar:
    - el 20 en la posición 1
    - el 40 en la posición 3
    Mostrá la lista final (debe quedar [10, 20, 30, 40, 50]).

18. Dada `palabras = ['hola', 'mundo']`, usá insert() para
    agregar 'desde' en la posición 1 y 'python' al final
    (posición 3). Mostrá la lista.

19. Empezá con `lista = [1, 2, 3, 4, 5]`. Usá insert(0, 0)
    para agregar un 0 al principio. Mostrá la lista.

20. Dada `letras = ['a', 'c', 'e']`, usá insert() para
    agregar 'b' entre 'a' y 'c', y 'd' entre 'c' y 'e'.
    La lista final debe quedar ['a', 'b', 'c', 'd', 'e'].
    Mostrá la lista.
"""
"""

============================================================
  BLOQUE 5 — remove() : eliminar por valor  (ej. 21 a 25)
============================================================

21. Dada `lista = [10, 20, 30, 40, 50]`, usá remove(30) para
    eliminar el valor 30. Mostrá la lista resultante.

22. Dada `frutas = ['manzana', 'banana', 'pera', 'uva']`,
    eliminá 'banana' con remove(). Mostrá la lista.

23. Dada `lista = [1, 2, 3, 2, 4, 2, 5]`, usá remove(2) UNA
    sola vez. Mostrá la lista. ¿Qué pasó con los otros 2?
    Anotalo en un comentario.

24. Dada `nombres = ['Ana', 'Luis', 'Pedro', 'María']`,
    eliminá 'Luis' con remove() y luego eliminá 'María' con
    remove(). Mostrá la lista final.

25. Dada `letras = ['a', 'b', 'c', 'd', 'e']`, eliminá la
    letra 'c' con remove(). Luego, con otro remove(), eliminá
    la letra 'a'. Mostrá la lista.

"""
"""
============================================================
  BLOQUE 6 — pop() : eliminar por índice  (ej. 26 a 30)
============================================================

26. Dada `lista = ['a', 'b', 'c', 'd']`, usá pop(1) para
    eliminar el elemento de índice 1. Guardá el valor
    eliminado en una variable `sacado` y mostrá `sacado` y
    la lista restante.

27. Dada `nums = [10, 20, 30, 40, 50]`, usá pop() SIN
    argumento para eliminar el último elemento. Mostrá la
    lista resultante.

28. Dada `lista = [1, 2, 3, 4, 5]`, usá pop(0) para eliminar
    el primer elemento. Mostrá la lista.

29. Dada `palabras = ['hola', 'mundo', 'desde', 'python']`,
    eliminá el último elemento con pop() y guardalo en una
    variable `ultima`. Mostrá `ultima` y la lista restante.

30. Dada `lista = [100, 200, 300, 400, 500]`, usá pop() tres
    veces seguidas (sin argumento) para eliminar los tres
    últimos elementos. Mostrá la lista final.
"""
"""

============================================================
  BLOQUE 7 — sort() : ordenar la lista original  (ej. 31 a 35)
============================================================

31. Dada `nums = [5, 2, 8, 1, 9, 3]`, ordenala de menor a
    mayor con .sort(). Mostrá la lista.

32. Dada `nums = [5, 2, 8, 1, 9, 3]`, ordenala de mayor a
    menor con .sort(reverse=True). Mostrá la lista.

33. Dada `palabras = ['banana', 'manzana', 'pera', 'uva']`,
    ordenala alfabéticamente con .sort(). Mostrá la lista.

34. Dada `palabras = ['banana', 'manzana', 'pera', 'uva']`,
    ordenala en orden alfabético INVERSO con .sort() y el
    parámetro adecuado. Mostrá la lista.

35. Dada `nums = [3, 1, 4, 1, 5, 9, 2, 6]`, ordenala con
    .sort() y luego invertila con .reverse(). Mostrá la lista
    final (debe quedar ordenada de mayor a menor).

"""
"""
============================================================
  BLOQUE 8 — reverse() : invertir el orden  (ej. 36 a 40)
============================================================

36. Dada `lista = [1, 2, 3, 4, 5]`, usá .reverse() para
    invertir el orden. Mostrá la lista.

37. Dada `palabras = ['hola', 'mundo', 'python']`, usá
    .reverse() para invertirla. Mostrá la lista.

38. Dada `nums = [10, 20, 30, 40, 50]`, usá .reverse() dos
    veces seguidas. Mostrá la lista. ¿Qué pasó? Anotalo en
    un comentario.

39. Dada `letras = ['a', 'b', 'c', 'd', 'e']`, primero
    ordenala con .sort() y luego invertila con .reverse().
    Mostrá la lista final.

40. Dada `nums = [3, 1, 4, 1, 5, 9, 2, 6]`, usá .reverse()
    SIN ordenar antes. Mostrá la lista. ¿En qué se diferencia
    de ordenar de mayor a menor? Anotalo en un comentario.
"""
"""

============================================================
  BLOQUE 9 — len() : longitud de la lista  (ej. 41 a 45)
============================================================

41. Dada `lista = [10, 20, 30, 40, 50]`, usá len() para
    mostrar cuántos elementos tiene.

42. Dada `vacia = []`, usá len() para mostrar su longitud.

43. Dada `nombres = ['Ana', 'Luis', 'Pedro', 'María', 'Juan']`,
    mostrá la longitud de la lista y luego el último elemento
    usando len() - 1 como índice.

44. Dada `nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`, usá len()
    para mostrar cuántos elementos hay y luego calculá el
    índice del medio con len(nums) // 2. Mostrá el elemento
    de ese índice.

45. Empezá con `lista = ['a', 'b', 'c']`. Agregá 3 elementos
    más con append() (los que quieras). Después usá len() para
    mostrar la longitud final.
"""
"""

============================================================
  BLOQUE 10 — sorted() : ordenar sin modificar la original
         (ej. 46 a 50)
============================================================

46. Dada `nums = [5, 2, 8, 1, 9, 3]`, usá sorted() para
    obtener una lista nueva ordenada SIN modificar la original.
    Mostrá ambas listas para verificar.

47. Dada `nums = [5, 2, 8, 1, 9, 3]`, usá sorted(nums,
    reverse=True) para obtener una lista nueva ordenada de
    mayor a menor. Mostrá la nueva lista y la original.

48. Dada `palabras = ['banana', 'manzana', 'pera', 'uva']`,
    usá sorted() para obtener una lista nueva ordenada
    alfabéticamente. Mostrá ambas listas.

49. Dada `nums = (5, 2, 8, 1, 9, 3)` (OJO: es una TUPLA, no
    una lista), usá sorted() para obtener una lista ordenada.
    Mostrá el resultado y su tipo con type().

50. Dada `palabras = ['python', 'es', 'genial', 'listas']`,
    usá sorted() con el parámetro `key=len` para ordenarlas
    por longitud (de la más corta a la más larga). Mostrá el
    resultado.
"""
"""

============================================================
  BLOQUE 11 — Recorrido con for  (ej. 51 a 65)
============================================================

51. Dada `frutas = ['manzana', 'banana', 'pera', 'uva']`,
    recorrela con un for y mostrá cada fruta en una línea.

52. Dada `nums = [10, 20, 30, 40, 50]`, recorrela con un for
    y mostrá cada número multiplicado por 2.

53. Dada `frutas = ['manzana', 'banana', 'pera', 'uva']`,
    recorrela con un for usando range(len()) y mostrá cada
    fruta junto con su índice (formato: "0: manzana").

54. Dada `frutas = ['manzana', 'banana', 'pera', 'uva']`,
    recorrela con un for usando enumerate() y mostrá cada
    fruta junto con su índice (formato: "0 - manzana").

55. Dada `edades = [12, 45, 8, 34, 67, 3, 22]`, recorrela con
    un for y mostrá solo las edades mayores o iguales a 18.

56. Dada `nums = [4, 7, 2, 9, 1, 6]`, recorrela con un for y
    calculá la suma de todos los elementos usando un
    acumulador. Mostrá la suma final.

57. Dada `palabras = ['hola', 'mundo', 'python', 'listas']`,
    recorrela con un for y construí una nueva lista `largos`
    que contenga solo las palabras de más de 4 letras.
    Mostrá `largos` al final.

58. Dada `nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`, recorrela
    con un for y contá cuántos números son pares. Usá un
    contador. Mostrá el total.

59. Dada `temps = [36.5, 37.0, 38.2, 36.8, 39.1, 37.2]`,
    recorrela con un for y calculá el promedio usando un
    acumulador y dividiendo por len(). Mostrá el promedio
    con 2 decimales.

60. Dada `nums = [10, -3, 5, -8, 0, 12, -1, 7]`, recorrela
    con un for y construí dos listas: `positivos` y `negativos`
    (el 0 no va en ninguna). Mostrá ambas al final.

61. Dada `palabras = ['hola', 'mundo', 'python']`, recorrela
    con un for y mostrá cada palabra en mayúsculas usando
    el método .upper().

62. Dada `nums = [1, 2, 3, 4, 5]`, recorrela con un for y
    calculá el producto de todos los elementos (1 * 2 * 3 * 4 * 5)
    usando un acumulador que empiece en 1. Mostrá el resultado.

63. Dada `letras = ['a', 'b', 'c', 'd', 'e']`, recorrela con
    un for y mostrá cada letra junto con su posición usando
    enumerate(), pero empezando la cuenta desde 1 (pista:
    enumerate(letras, start=1)).

64. Dada `nums = [5, 2, 8, 1, 9, 3]`, recorrela con un for y
    encontrá el valor máximo usando un acumulador (empezá con
    el primer elemento y compará cada uno). Mostrá el máximo.

65. Dada `palabras = ['hola', 'mundo', 'python', 'listas']`,
    recorrela con un for y construí una nueva lista `longitudes`
    que contenga la longitud de cada palabra (usando len()
    sobre cada palabra). Mostrá `longitudes` al final.

"""
