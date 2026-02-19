import pandas as pd

data = {
    'Producto': ['Arroz 5kg', 'Atun', 'Leche Gloria', 'Aceite'],
    'Precio': [22.00, 5.50, 4.20, 9.00]
}

df = pd.DataFrame(data)


def clasificacion(precio):
    if precio > 15:
        return 'Caro'
    elif precio >=5:
        return 'Medio'
    elif precio < 5:
        return 'Barato'
    

df['ClasificarPrecio'] = df['Precio'].apply(clasificacion)

print(df)