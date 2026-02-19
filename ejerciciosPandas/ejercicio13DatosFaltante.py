import pandas as pd

usuarios = {
    'Nombre': ['Carlos', 'Elena', 'Pedro'],
    'Edad': [25, None, 30],
    'Ciudad': ['Lima', 'Cusco', None]
}

df_users = pd.DataFrame(usuarios)

promedio_edad = df_users['Edad'].mean()
df_users['Edad'] = df_users['Edad'].fillna(promedio_edad)


df_users['Ciudad'] = df_users['Ciudad'].fillna('No especificado')

print('Datos de usuarios completados:\n', df_users)
