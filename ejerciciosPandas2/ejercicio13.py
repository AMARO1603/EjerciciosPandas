import pandas as pd

data_mina = {
    'Flota': ['F1', 'F1', 'F2', 'F2', 'F1'],
    'Camion': ['C-01', 'C-02', 'C-03', 'C-04', 'C-01'],
    'Toneladas': [400, 450, 500, 500, 350]
}
df_mina = pd.DataFrame(data_mina)


df_mina['Porcentaje_Flota'] = df_mina.groupby('Flota')['Toneladas'].transform(lambda x: (x/x.sum())*100)

print(df_mina)