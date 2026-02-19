import pandas as pd

# Tabla A: Catálogo de Camiones (Llave: ID)
df_camiones = pd.DataFrame({
    'ID': ['C01', 'C02', 'C03'],
    'Modelo': ['CAT-797', 'Komatsu-930', 'CAT-745']
})

# Tabla B: Pesajes del día
df_pesajes = pd.DataFrame({
    # El C04 es un camión externo (no está en mi catálogo)
    'ID': ['C01', 'C03', 'C04'],
    'Toneladas': [400, 380, 420]
})


informe_inner = pd.merge(df_camiones, df_pesajes, on='ID', how='inner')


print(informe_inner)