# Función para determinar la cantidad exacta a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz de artículos
# [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    [101, "Teclado", 8, 15],
    [102, "Mouse", 20, 10],
    [103, "Monitor", 3, 8],
    [104, "Impresora", 5, 5],
    [105, "Memoria USB", 12, 20]
]

# Imprimir lista de pedidos
print("===== LISTA DE PEDIDOS =====")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"Código: {codigo}")
    print(f"Artículo: {nombre}")
    print(f"Cantidad a pedir: {cantidad_pedir}")
    print("-" * 30)