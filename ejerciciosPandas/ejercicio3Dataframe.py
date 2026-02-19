import pandas as pd

datos = {
    'Componenete': ['RTX 4060', 'Mouse Logitech', 'Monitor 144hz', 'Teclado Mecánico', 'SSD 1TB'],
    'Precio': [1600, 150, 850, 450, 380],
    'Stock': [5, 50, 3, 20, 8]
}

df = pd.DataFrame(datos)

Caros_sinStock = df[(df['Precio'] > 500) & (df['Stock'] < 10)]


print('Productos caros y poco Stock:\n', Caros_sinStock)
