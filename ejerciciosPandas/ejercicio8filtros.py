import pandas as pd

data_usuarios = {
    'Username': ['alex99', 'mar_12', 'dev_zero', 'user_beta', 'tron_x'],
    'Dias_Inactivo': [10, 45, 5, 60, 15],
    'Deuda_Soles': [0, 50, 0, 120, 200]
}
df = pd.DataFrame(data_usuarios)


deudad_inactividad = df[(df['Deuda_Soles']>0) & (df['Dias_Inactivo'] > 30)]

print('Usuarios con deuda e inactividad:\n', deudad_inactividad)
