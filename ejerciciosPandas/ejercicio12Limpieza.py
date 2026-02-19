import pandas as pd

compras = {
    'ID_Producto': [50, 51, 50, 52],
    'Precio': [10.5, 20.0, 12.0, 15.0]
}
df_compras = pd.DataFrame(compras)

df_compras.drop_duplicates(subset=['ID_Producto'], keep='last', inplace=True)


print(df_compras)