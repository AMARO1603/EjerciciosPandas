import pandas as pd

reporte_diario = {
    'Sede': ['SJL', 'SJL', 'Miraflores', 'Miraflores', 'SJL', 'Miraflores'],
    'Categoria': ['Abarrotes', 'Limpieza', 'Abarrotes', 'Limpieza', 'Abarrotes', 'Limpieza'],
    'Venta_Soles': [50.50, 20.0, 120.0, 45.0, 30.0, 60.0],
    'Unidades': [5, 2, 10, 3, 2, 4]
}
df = pd.DataFrame(reporte_diario)

reporte_final = df.groupby(['Sede', 'Categoria']).agg({
    'Venta_Soles': 'sum',
    'Unidades': 'mean'
}).reset_index()

reporte_final.columns = ['Sede', 'Categoria', 'VentaTotal', 'PromedioUnidades']


print(reporte_final)
