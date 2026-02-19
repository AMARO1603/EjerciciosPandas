import pandas as pd

data = {
    'Producto': ['Leche', 'Leche', 'Arroz', 'Arroz'],
    'Stock': [10, 20, 5, 15]
}
df_bodega = pd.DataFrame(data)

res1 = df_bodega.groupby('Producto')['Stock'].agg(['min', 'max']).reset_index()

print(res1)
