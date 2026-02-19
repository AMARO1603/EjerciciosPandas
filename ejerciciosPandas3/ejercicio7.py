import pandas as pd

df_empleo = pd.read_csv('Trim Jul-Ago-Set06_Muestra.csv')

df_empleo.columns = df_empleo.columns.str.strip().str.lower()


df_empleo['ingreso'] = pd.to_numeric(
    df_empleo['ingtot'], errors='coerce').fillna(0)
df_empleo['edad'] = pd.to_numeric(df_empleo['p108'], errors='coerce').fillna(0)


def segmentar(e):

    if e < 18:
        return 'Menor'
    elif e <= 60:
        return 'Adulto'
    else:
        return 'Adulto Mayor'


df_empleo['rango_etario'] = df_empleo['edad'].apply(segmentar)


reporte = df_empleo.groupby(['estrato', 'rango_etario']).agg(
    promedio_soles=('ingreso', 'mean'),
    cantidad_personas=('ingreso', 'count')
)

reporte.to_csv('reporte_gerencial_v1.csv', index=False)
