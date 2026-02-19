import pandas as pd

reporte = {
    'Minuto': [1, 2, 3, 4],
    'Humedad': [65, 68, None, 66]
}

df_sensor = pd.DataFrame(reporte)

valor_medio = df_sensor['Humedad'].mean()

df_sensor['Humedad'] = df_sensor['Humedad'].fillna(valor_medio)

print(df_sensor)
