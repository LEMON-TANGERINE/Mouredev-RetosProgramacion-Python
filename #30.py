"""
#30 ORDENA LA LISTA   Fácil #29 2022
/*
 * Crea una función que ordene y retorne una matriz de números.
 * - La función recibirá un listado (por ejemplo [2, 4, 6, 8, 9]) y un parámetro
 *   adicional "Asc" o "Desc" para indicar si debe ordenarse de menor a mayor
 *   o de mayor a menor.
 * - No se pueden utilizar funciones propias del lenguaje que lo resuelvan
 *   automáticamente.
 */
"""
# Bubble sort
def ordenar(lista, orden):
    if orden == "Asc":
        for posicion in range(len(lista)):
            for j in range(len(lista) - 1 - posicion):
                if lista[j] > lista[j + 1]:
                    lista[j], lista[j + 1] = lista[j + 1], lista[j]

    elif orden == "Desc":
        for posicion in range(len(lista)):
            for j in range(len(lista) - 1 - posicion):
                if lista[j] < lista[j + 1]:
                    lista[j], lista[j + 1] = lista[j + 1], lista[j]
    
    else:
        return 'Parámetro inválido. Asegurate de introducir una lista de números y el orden ("Asc" o  "Desc").'

    return lista


# Selection Sort Tradicional
def ordenar(lista, orden):
    if orden == "Asc":
        for i in range(len(lista)):
            indice_minimo = i
            for j in range(i + 1, len(lista)):
                if lista[j] < lista[indice_minimo]:
                    indice_minimo = j
            lista[i], lista[indice_minimo] = lista[indice_minimo], lista[i]

    elif orden == "Desc":
        for i in range(len(lista)):
            indice_maximo = i
            for j in range(i + 1, len(lista)):
                if lista[j] > lista[indice_maximo]:
                    indice_maximo = j
            lista[i], lista[indice_maximo] = lista[indice_maximo], lista[i]

    else:
        return 'Parámetro inválido. Asegurate de introducir una lista de números y el orden ("Asc" o "Desc").'

    return lista


# Selection Sort con min()/max()
def ordenar(lista, orden):
    resultado = []

    if orden == "Asc":
        for numero in range(len(lista)):
            resultado.append(min(lista))
            lista.remove(min(lista))

    elif orden == "Desc":        
        for numero in range(len(lista)):
            resultado.append(max(lista))
            lista.remove(max(lista))

    else:
        return 'Parámetro inválido. Asegurate de introducir una lista de números y el orden ("Asc" o  "Desc").'

    return resultado



# COMPROBACIONES
print(ordenar([1, 6, 2, 7, 8, 4], "Asc"))   # -> [1, 2, 4, 6, 7, 8]
print(ordenar([3, 6, 1, 3, 9, 2], "Desc"))  # -> [9, 6, 3, 3, 2, 1]
print(ordenar([-5, 10, 0, -2, 3], "Asc"))   # -> [-5, -2, 0, 3, 10]
print(ordenar([-5, 10, 0, -2, 3], "Desc"))  # -> [10, 3, 0, -2, -5]