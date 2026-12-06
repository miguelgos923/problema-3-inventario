# Problema 3: Control de inventario y reabastecimiento

# Matriz: [codigo, nombre, stock_actual, stock_minimo]
inventario = [
    ["A001", "Arroz", 12, 20],
    ["A002", "Aceite", 25, 15],
    ["A003", "Azucar", 6, 18],
    ["A004", "Leche", 10, 10],
    ["A005", "Cafe", 4, 12]
]

# Funcion que calcula la cantidad exacta que se debe pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Recorrer la matriz y mostrar el informe
print("INFORME DE REABASTECIMIENTO")
print("---------------------------")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print(nombre, "- Cantidad a solicitar:", cantidad)
