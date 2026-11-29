"""
#29 MÁQUINA EXPENDEDORA   Medio #28 2022
/*
 * Simula el funcionamiento de una máquina expendedora creando una operación
 * que reciba dinero (array de monedas) y un número que indique la selección
 * del producto.
 * - El programa retornará el nombre del producto y un array con el dinero
 *   de vuelta (con el menor número de monedas).
 * - Si el dinero es insuficiente o el número de producto no existe,
 *   deberá indicarse con un mensaje y retornar todas las monedas.
 * - Si no hay dinero de vuelta, el array se retornará vacío.
 * - Para que resulte más simple, trabajaremos en céntimos con monedas
 *   de 5, 10, 50, 100 y 200.
 * - Debemos controlar que las monedas enviadas estén dentro de las soportadas.
 */
"""
def maquina_expendedora(monedas, seleccion):    # La función recibe dos argumentos, las monedas introducidas en céntimos (5, 10, 50, 100 o 200) en formato lista y la selección del producto (el número).
    productos = {
        1: ("Patatas", 150),      # 1,50 €
        2: ("Sándwich", 235),     # 2,35 €
        3: ("Chocolatina", 120),  # 1,20 €
        4: ("Zumo", 100),         # 1,00 €
        5: ("Chicles", 65)        # 0,65 €
        }

    if seleccion not in productos:
        return "Número de producto inválido", monedas

    monedas_soportadas = [5, 10, 50, 100, 200]  # Esas son las monedas soportadas por la máquina expendedora.
    match monedas: 
        case list() if all(moneda in monedas_soportadas for moneda in monedas):
            cambio = sum(monedas) - productos[seleccion][1]
        case _:
            return "Moneda no soportada", monedas

    if cambio < 0:  # Si el cambio es negativo eso quiere decir que el producto vale más que el número de monedas introducido por lo que no son suficientes.
        return "Número de monedas insuficiente", monedas

    monedas_vuelta = []
    for moneda in sorted(monedas_soportadas, reverse=True): # Vamos devolviendo las monedas de vuelta, empezando por la mayor posible.
        while cambio >= moneda:     # Mientras el cambio sea mayor que la moneda correspondiente, la añadimos a las monedas de vuelta y la quitamos del cambio.
            monedas_vuelta.append(moneda)
            cambio -= moneda

    return productos[seleccion][0], monedas_vuelta # Finalmente, devolvemos el producto elegido y el cambio en monedas



# COMPROBACIONES
print(maquina_expendedora([100, 50], 4))  # -> ('Zumo', [50])
print(maquina_expendedora([100], 4))      # -> ('Zumo', [])
print(maquina_expendedora([100, 50], 2))  # -> ('Número de monedas insuficiente', [100, 50])
print(maquina_expendedora([100, 100], 9)) # -> ('Número de producto inválido', [100, 100])
print(maquina_expendedora([100, 20], 1))  # -> ('Moneda no soportada', [100, 20])