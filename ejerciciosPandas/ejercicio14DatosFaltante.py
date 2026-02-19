import pandas as pd

lecturas = {
    'Sensor_ID': [1, 2, 1, 3, 2],
    'Temperatura': [22.5, None, 22.5, 24.0, None],
    'Timestamp': ['10:00', '10:01', '10:00', '10:02', '10:01']
}
df_sensores = pd.DataFrame(lecturas)

df_sensores.drop_duplicates(subset=['Sensor_ID', 'Timestamp'], inplace=True)

df_sensores['Temperatura'] = df_sensores['Temperatura'].fillna(-99.0)

print('Reporte de los procesos necesarios:\n', df_sensores)
