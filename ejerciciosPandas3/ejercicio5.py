import pandas as pd


ventas = pd.DataFrame({'ID_Prod': [1, 2, 1], 'Monto': [100, 200, 150]})
productos = pd.DataFrame({'ID_Prod': [1, 2], 'Categoria': [
                         'Electrónicos', 'Línea Blanca']})


df_unido = pd.merge(ventas, productos, on='ID_Prod', how='left')


reporte = df_unido.groupby('Categoria')['Monto'].sum().reset_index()

print(reporte)
