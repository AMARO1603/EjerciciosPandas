import pandas as pd

notas_data = {
    'Alumno': ['Castillo', 'García', 'Pérez', 'Rodriguez', 'Sánchez'],
    'Nota': [18, 11, None, 14, None]
}

df_notas = pd.DataFrame(notas_data)

promedio_salon = df_notas['Nota'].mean()

df_notas['Nota'] = df_notas['Nota'].fillna(promedio_salon)

print(df_notas[0:3])