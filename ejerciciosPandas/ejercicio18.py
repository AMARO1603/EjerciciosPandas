import pandas as pd

servidores = {
    'ID': [101, 102, 103, 104, 105],
    'Carga_CPU_%': [85, 40, 95, 20, 99],
    'Memoria_Libre_GB': [2, 16, 1, 32, 0.5],
    'Ubicacion': ['Sede-A', 'Sede-B', 'Sede-A', 'Sede-C', 'Sede-A']
}
df_srv = pd.DataFrame(servidores)


carga_max = df_srv[df_srv['Carga_CPU_%'] > 90]

print(carga_max.iloc[:,[0,3]])


Sede_A = df_srv[df_srv['Ubicacion']=='Sede-A']

Sede_A['Memoria_Libre_GB'].mean()

print(Sede_A)