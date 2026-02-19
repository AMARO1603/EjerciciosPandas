import pandas as pd


usuarios = {
    'Nombre': ['Admin', 'Soporte', 'User1', 'User2', 'Guest'],
    'ID_Red': [101, 102, 103, 104, 105],
    'Nivel_Acceso': [10, 8, 5, 5, 1],
    'Ultimo_Log': ['2026-01-01', '2026-01-02', '2026-01-05', '2026-01-05', '2026-01-06']
}

df = pd.DataFrame(usuarios)

respuesta = df.iloc[0:2, 1:3]

print('Datos para una auditoria\n', respuesta)
