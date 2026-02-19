import pandas as pd

ventas_data = {
    'Producto': ['Inca Kola 2L', 'Arroz Costeño 5Kg', 'Aceite Primor'],
    'Precio_Neto': [10.50, 22.00, 8.50]
}

df_ventas = pd.DataFrame(ventas_data)


def calcular_igv(precio):
    return precio * 0.18


df_ventas['Precio_igv'] = calcular_igv(df_ventas['Precio_Neto'])

print(df_ventas)
