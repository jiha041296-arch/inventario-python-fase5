
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion
# Codigo: 213022
# Fase 5 - Evaluacion Final POA
# Problema 3: Control de inventario y reabastecimiento
# Estudiante: Jorge Ivan Hernandez Areiza

# Matriz con la informacion de los articulos
# [Codigo, Nombre, Stock actual, Stock minimo]

inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 2, 8],
    ["A004", "Impresora", 10, 10],
    ["A005", "Memoria USB", 3, 12]
]


# Funcion para calcular la cantidad de articulos a pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Programa principal
print("========================================")
print("       CONTROL DE INVENTARIO")
print("========================================")

# Recorrer la matriz y mostrar los resultados
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("Articulo:", nombre)
    print("Codigo:", codigo)
    print("Cantidad a solicitar:", cantidad_pedir)
    print("----------------------------------------")

print("Proceso de inventario finalizado.")
