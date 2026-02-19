import pandas as pd

data = {
    'Codigo_Alumno': ['U101', 'U102', 'U101', 'U103', 'U101'],
    'Nombre': ['Juan', 'Ana', 'Juan', 'Luis', 'Juan'],
    'Hora_Entrada': ['08:00', '08:05', '08:00', '08:10', '08:00']
}

df = pd.DataFrame(data)

df_limpio = df.drop_duplicates()


print('Datos duplicados eliminados\n', df_limpio)
