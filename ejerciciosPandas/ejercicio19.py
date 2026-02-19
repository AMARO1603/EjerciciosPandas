import pandas as pd

api_logs = {
    'Servicio': ['Auth', 'Pagos', 'Inventario', 'Auth', 'Pagos', 'Envios'],
    'Latencia_ms': [120, None, 450, 120, 300, 600],
    'Codigo_HTTP': [200, 500, 200, 200, 200, 404]
}

df_api = pd.DataFrame(api_logs)

df_api.drop_duplicates(inplace=True)

latencia_promedio = df_api['Latencia_ms'].mean()

df_api['Latencia_ms'] = df_api['Latencia_ms'].fillna(latencia_promedio)

print(df_api.iloc[-2:,0:2])

