"""
#31 MARCO DE PALABRAS   Fácil #30 2022
/*
 * Crea una función que reciba un texto y muestre cada palabra en una línea,
 * formando un marco rectangular de asteriscos.
 * - ¿Qué te parece el reto? Se vería así:
 *   **********
 *   * ¿Qué   *
 *   * te     *
 *   * parece *
 *   * el     *
 *   * reto?  *
 *   **********
 */
"""
def marco_de_palabras(texto):
    palabras = texto.split()

    if not palabras:    # Comprobamos que el texto no esté vacío o que no tenga solo espacios.
        return

    mas_larga = len(max(palabras, key=len))
    borde = (mas_larga + 4) * "*"   # El ancho del marco es la longitud de la palabra más larga, más 4 caracteres (2 asteriscos y 2 espacios a los lados). 

    print(borde)   # Imprimimos la parte de arriba del marco, que es el ancho total.

    for palabra in palabras:    # Imprimimos cada palabra a la izquierda, con un asterisco y un espacio a cada lado.
        print(f"* {palabra.ljust(mas_larga)} *")

    print(borde)   # Imprimimos la parte de abajo del marco, que es también el ancho total.



# COMPROBACIONES
marco_de_palabras("¿Qué te parece el reto?")
marco_de_palabras("Python")
marco_de_palabras("")
marco_de_palabras("     ")
marco_de_palabras("Hola    mundo\nesto   es  Python")