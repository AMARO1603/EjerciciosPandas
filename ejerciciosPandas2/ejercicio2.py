import pandas as pd

inventario_bodega = {
    'Producto': ['Leche Gloria', 'Fideos Anita', 'Galletas Soda'],
    'Precio_compra': [3.20, 1.50, 0.60],
    'Precio_Venta': [4.50, 2.00, 1.20]
}
df_stock = pd.DataFrame(inventario_bodega)


def calcular_ganancia_neta(venta, compra):
    return venta - compra


df_stock['Ganancia'] = calcular_ganancia_neta(df_stock['Precio_Venta'],
                                              df_stock['Precio_compra'])

print('El stock es :\n', df_stock)
