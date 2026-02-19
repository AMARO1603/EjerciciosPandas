import pandas as pd

# Datos de transacciones en una agencia bancaria en Lima
transacciones = {
    'Sede': ['Centro Lima', 'Centro Lima', 'Miraflores', 'Miraflores', 'Centro Lima'],
    'Tipo_Transaccion': ['Depósito', 'Retiro', 'Depósito', 'Depósito', 'Retiro'],
    'Monto_Soles': [1500, 200, 3000, 4500, 500]
}
df_banco = pd.DataFrame(transacciones)

reporte_final = df_banco.groupby(['Sede', 'Tipo_Transaccion'])[
    'Monto_Soles'].sum().reset_index()

reporte_final.columns = ['Sede', 'Tipo_Transaccion', 'Total']
print('Reporte final:\n', reporte_final)
