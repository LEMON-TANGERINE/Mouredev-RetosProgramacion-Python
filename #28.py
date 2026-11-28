"""
#28 VECTORES ORTOGONALES   Fácil #27 2022
/*
 * Crea un programa que determine si dos vectores son ortogonales.
 * - Los dos array deben tener la misma longitud.
 * - Cada vector se podría representar como un array. Ejemplo: [1, -2]
 */
"""
def ortogonales(lista1, lista2):
    if len(lista1) != len(lista2) or not(lista1):   # Comprobamos que tengan la misma longitud y no estén vacíos. not (lista1) es lo mismo len(lista1) == 0, ambas sriven para comprobar que no esté vacía.
        return 

    producto = 0
    for i in range(len(lista1)):    # Dos vectores son ortogonales cuando su productor escalar es 0. El producto escalar de dos vectores de dos dimensiones es (x1 * x2) + (y1 * y2)
        producto += lista1[i] * lista2[i]

    return producto == 0    # Si producto es cero entonces son ortogonales y por lo tanto devolvemos True.



# COMPROBACIONES
print(ortogonales([1, -2], [2, 1]))        # -> True
print(ortogonales([1, 2, 3], [4, -5, 2]))  # -> True
print(ortogonales([1, -2], [2, 1, 5]))     # -> False