import pandas as pd

logs = {
    'Timestamp': ['10:00', '10:05', '10:10', '10:15', '10:20'],
    'Modulo': ['Auth', 'DB', 'Auth', 'API', 'UI'],
    'Codigo_Error': [401, 500, 401, 404, 200],
    'Mensaje': ['Unauthorized', 'Timeout', 'Unauthorized', 'Not Found', 'Success']
}
df_logs = pd.DataFrame(logs)


logs_errores = df_logs.iloc[-3:, 1:3]

print('Logs de errores:\n', logs_errores)
