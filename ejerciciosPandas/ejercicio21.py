import pandas as pd

hardware = {
    'ID': [1, 1, 2, 3, 4],
    'Componente': ['SSD 1TB', 'SSD 1TB', 'Mouse', 'Monitor', 'Teclado'],
    'Precio_USD': [100.0, 100.0, None, 250.0, None]
}
df_hw = pd.DataFrame(hardware)


df_hw.drop_duplicates(subset='ID', inplace=True)

df_hw['Precio_USD'] = df_hw['Precio_USD'].fillna(50.0)

precio_mayor = df_hw[df_hw['Precio_USD'] > 80]


print(precio_mayor)
