import pandas as pd

login_data = {
    'User': ['admin', 'jdoe', 'admin', 'guest', 'admin', 'jdoe'],
    'Intentos_Fallidos': [5, 1, 12, 0, 8, 2],
    'Ubicacion': ['Lima', 'Cusco', 'Lima', 'Arequipa', 'Lima', 'Cusco'],
    'Sistema_Operativo': ['Windows', 'Linux', 'Windows', 'Android', 'Windows', 'Linux']
}
df_seguridad = pd.DataFrame(login_data)

sospechosos = df_seguridad[df_seguridad['Intentos_Fallidos'] > 10]

df_seguridad.iloc[1:5, [0, 2]]

usuarios_windows = df_seguridad[df_seguridad['Sistema_Operativo'] == 'Windows']

usuarios_windows['Intentos_Fallidos'].mean()

print(usuarios_windows)
