import pandas as pd

transacciones = {
    'Sede': ['SJL', 'SJL', 'Miraflores', 'Miraflores', 'SJL'],
    'Usuario': ['U1', 'U2', 'U3', 'U4', 'U5'],
    'Monto': [100, 150, 5000, 4800, 900]
}
df_banco = pd.DataFrame(transacciones)

df_banco['Promedio_Sede'] = df_banco.groupby('Sede')['Monto'].transform('mean')

df_banco['Alerta'] = df_banco['Monto'] > (df_banco['Promedio_Sede']*3)

print(df_banco)
