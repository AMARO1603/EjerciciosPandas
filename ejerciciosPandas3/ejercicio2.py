import pandas as pd

# Tabla Maestros
df_clientes = pd.DataFrame({
    'DNI': [1001, 1002, 1003],
    'Nombre': ['Juan', 'Ana', 'Pedro']
})

# Tabla de Tarjetas
df_tarjetas = pd.DataFrame({
    'DNI': [1001],  # Solo Juan tiene tarjeta
    'Deuda': [5000]
})


df_banco = pd.merge(df_clientes, df_tarjetas, on='DNI', how='left')

df_banco['Deuda'] = df_banco['Deuda'].fillna(0)


print(df_banco)
