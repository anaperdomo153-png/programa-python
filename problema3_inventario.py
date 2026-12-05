"""
Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
Problema 3: Reabastecimiento de inventario.

Dada una matriz de inventario con el formato
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
el programa determina la cantidad exacta que se debe pedir de cada artículo.
"""


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir de un artículo.

    Si el stock actual es menor que el mínimo: mínimo - actual.
    Si el stock actual es mayor o igual al mínimo: 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def crear_inventario():
    """Matriz de inventario: [código, nombre, stock actual, stock mínimo]."""
    return [
        ["A001", "Harina de trigo (kg)", 12, 30],
        ["A002", "Azúcar (kg)", 25, 20],
        ["A003", "Levadura (paquete)", 5, 10],
        ["A004", "Mantequilla (kg)", 8, 8],
        ["A005", "Huevos (cubeta)", 3, 12],
        ["A006", "Sal (kg)", 15, 5],
    ]


def validar_fila(fila):
    """Verifica que la fila tenga 4 datos y que los stocks sean enteros >= 0."""
    if len(fila) != 4:
        return False
    actual, minimo = fila[2], fila[3]
    return (isinstance(actual, int) and isinstance(minimo, int)
            and actual >= 0 and minimo >= 0)


def generar_informe(inventario):
    """Muestra la lista de artículos con la cantidad exacta a solicitar."""
    print("=" * 62)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)
    print(f"{'Artículo':<28}{'Actual':>8}{'Mínimo':>8}{'A pedir':>10}")
    print("-" * 62)

    total_a_reponer = 0
    for fila in inventario:                       # estructura repetitiva
        if not validar_fila(fila):
            print(f"Fila inválida omitida: {fila}")
            continue
        nombre, actual, minimo = fila[1], fila[2], fila[3]
        pedir = calcular_cantidad_a_pedir(actual, minimo)
        if pedir > 0:
            total_a_reponer += 1
        print(f"{nombre:<28}{actual:>8}{minimo:>8}{pedir:>10}")

    print("-" * 62)
    print(f"Artículos que requieren reabastecimiento: {total_a_reponer}")


def main():
    inventario = crear_inventario()
    generar_informe(inventario)


if __name__ == "__main__":
    main()
