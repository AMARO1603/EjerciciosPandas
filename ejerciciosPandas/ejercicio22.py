import pandas as pd

datos_bodega = {
    'ID_Venta': [10, 11, 10, 12, 13, 14],
    'Producto': ['Inca Kola 2L', 'Pan Galleta', ' Inca Kola 2L', 'Arroz Costeño', 'Leche Gloria', 'Fideos'],
    'Monto_Soles': [12.50, 5.00, 12.50, None, 4.20, None],
    'Distrito': ['SJL', 'Miraflores', 'SJL', 'SJL', 'Los Olivos', 'SJL']
}

df_bodega = pd.DataFrame(datos_bodega)

df_bodega.drop_duplicates(subset=['ID_Venta'],inplace=True)

df_bodega['Monto_Soles'] = df_bodega['Monto_Soles'].fillna(7.50)

ventas_sjl = df_bodega[df_bodega['Distrito'] == 'SJL']

print(ventas_sjl.iloc[:, 1:3])
