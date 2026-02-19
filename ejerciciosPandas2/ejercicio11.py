import pandas as pd

transacciones = {
    'Sede': ['SJL', 'SJL', 'SJL', 'Miraflores', 'Miraflores'],
    # El cliente 111 fue dos veces a SJL
    'DNI_Cliente': [111, 111, 222, 333, 333],
    'Monto': [50, 100, 200, 500, 50]
}
df = pd.DataFrame(transacciones)

reporte = df.groupby('Sede').agg({
    'Monto': 'sum',
    'DNI_Cliente': 'nunique'
}).reset_index()


reporte.columns = ['Sede','Monto Total','Cliente Unico']
print(reporte)
