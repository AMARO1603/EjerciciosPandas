import pandas as pd

# Nota: Representamos un valor vacío simplemente como None o un string vacío en este ejemplo
inventario = {
    'Componente': ['RAM 8GB', 'SSD 240GB', 'RAM 8GB', 'Monitor 24"', 'Teclado'],
    'Precio': [150.0, 110.0, 150.0, None, 45.0]
}
df_inv = pd.DataFrame(inventario)


df_inv.drop_duplicates(inplace=True)


