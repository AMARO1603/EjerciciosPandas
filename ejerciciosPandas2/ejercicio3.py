import pandas as pd

pedidos = {
    'Insumo': ['Harina', 'Azúcar', 'Avena'],
    'Peso_Lb': [10.5, 5.0, 2.2]
}

df_pedidos = pd.DataFrame(pedidos)


def convertir_a_kilos(libras):
    return libras * 0.45

df_pedidos['Peso_Kg'] = convertir_a_kilos(df_pedidos['Peso_Lb'])

print(df_pedidos)