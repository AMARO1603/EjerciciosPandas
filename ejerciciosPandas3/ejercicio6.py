import pandas as pd

# Lectura de un CSV (Comúnmente usado por su velocidad)
# Tip: En Perú, muchos CSV usan ';' en lugar de ',' por la configuración de Excel
df_empleo = pd.read_csv('Trim Jul-Ago-Set06_Muestra.csv')


df_empleo.columns = df_empleo.columns.str.strip()

if 'ingtot' in df_empleo.columns:
    print("¡Columna 'ingtot' encontrada y limpia!")
    
    # 4. Conversión y corrección de fillna
    # Corregimos .filla(0) por .fillna(0)
    df_empleo['ingreso'] = pd.to_numeric(df_empleo['ingtot'], errors='coerce').fillna(0)
    
    print(df_empleo[['ingtot', 'ingreso']].head())
else:
    print("Error: La columna aún no se encuentra. Estas son las columnas disponibles:")
    print(df_empleo.columns.tolist())



df_empleo['ingreso'] = pd.to_numeric(df_empleo['ingtot'], errors='coerce').fillna(0)


def definir_segmento(edad):
    if edad < 18:
        return 'Menor de Edad'
    elif edad <=65:
        return 'Adulto Laboral'
    else:
        return 'Jubilado'
    
df_empleo['categoria_persona'] = df_empleo['p108'].apply(definir_segmento)

reporte_gerencial = df_empleo.groupby(['estrato','categoria_persona'])['ingreso'].mean().reset_index()


print(reporte_gerencial)


