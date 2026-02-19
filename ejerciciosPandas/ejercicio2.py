import pandas as pd

data = {
    'Producto': ['Laptop', 'Mouse', 'Monitor', 'Teclado', 'Laptop'],
    'Precio': [1200, 25, 300, 75, 1300],
    'Stock': [5, 50, 0, 20, 2]
}

df = pd.DataFrame(data)

# Productos caros

caros = df[df['Precio'] > 100]

print('Productos Caros\n', caros)

# Productos con 0 stock

sinStock = df[df['Stock'] == 0]

print('\nProductos sin Stock:\n', sinStock)


print("\nFila 1 a 3: \n", df.iloc[1:4])
