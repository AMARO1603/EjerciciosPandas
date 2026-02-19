import pandas as pd

df_planilla = pd.DataFrame({
    'COD_EMP': [501, 502],
    'Sueldo': [3000, 4500]
})

df_seguridad = pd.DataFrame({
    'ID_TRABAJADOR': [501, 502],
    'Acceso_Mina': ['Sí', 'No']
})

df_final = pd.merge(df_planilla, df_seguridad,
                    left_on='COD_EMP', right_on='ID_TRABAJADOR')

df_final = df_final.drop(columns=['ID_TRABAJADOR'])

print(df_final)
