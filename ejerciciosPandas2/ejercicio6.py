import pandas as pd

data = {
    'Producto': ['Arroz', 'Fideos', 'Gaseosas', 'Aceite'],
    'Tipo': ['Primera Necesidad', 'Primera Necesidad', 'Otros', 'Primera Necesidad'],
    'Stock': [5, 20, 3, 8]
}

df_stock = pd.DataFrame(data)


def verificar_pedido(fila):
    tipo = fila['Tipo']
    stock = fila['Stock']

    if tipo == 'Primera Necesidad' and stock < 10:
        return 'Urgente'
    else:
        return 'Normal'


df_stock['Verificar_Pedido'] = df_stock.apply(verificar_pedido, axis=1)

print(df_stock)
