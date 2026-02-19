import pandas as pd

df_gps = pd.DataFrame({
    'Unidad': ['U10'],
    'Ubicacion': ['Tajo Sur'],
    'Hora': ['10:00']
})

df_operador = pd.DataFrame({
    'Unidad': ['U10'],
    'Ubicacion': ['Taller'],
    'Comentario': ['Reparación']
})


df_auditoria = pd.merge(df_gps, df_operador, on='Unidad',
                        suffixes=('_GPS', '_Manual'))


print(df_auditoria)