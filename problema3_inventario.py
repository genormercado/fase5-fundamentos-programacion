# ==============================================================================
# Universidad Nacional Abierta y a Distancia (UNAD)
# Estudiante: Genor Danoy Mercado Rangel
# Grupo: [Escribe aquí tu número de grupo]
# Programa: Ingeniería de Sistemas
# Centro: [Escribe aquí tu CEAD]
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 3: Control de Inventario
# ==============================================================================

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo según su stock.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_informe_reabastecimiento(inventario):
    """
    Recorre la matriz de inventario y muestra el nombre de cada artículo
    junto con la cantidad exacta a solicitar.
    """
    print("=" * 55)
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO       ")
    print("=" * 55)
    print(f"{'Artículo':<30} | {'Cantidad a pedir':>18}")
    print("-" * 55)

    for articulo in inventario:
        # Formato de fila: [Código, Nombre, Stock actual, Stock mínimo]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<30} | {cantidad_pedir:>10} unidades")

    print("=" * 55)


def main():
    # Matriz de inventario: [Código, Nombre del artículo, Stock actual, Stock mínimo]
    inventario = [
        ["ART-001", "Teclado Mecánico", 5, 12],
        ["ART-002", "Mouse Inalámbrico", 20, 15],
        ["ART-003", "Monitor 27 pulgadas", 3, 8],
        ["ART-004", "Cable HDMI 2m", 10, 10],
        ["ART-005", "Audífonos USB", 4, 15],
        ["ART-006", "Memoria USB 64GB", 25, 20]
    ]

    mostrar_informe_reabastecimiento(inventario)


if __name__ == "__main__":
    main()