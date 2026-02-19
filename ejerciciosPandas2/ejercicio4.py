import pandas as pd

ventas_mensuales = {
    'Mes': ['Enero', 'Febrero', 'Marzo'],
    'Ventas_Brutas': [5000, 6200, 4800],
    'Descuento_Global': [100, 150, 50]
}

df_ventas = pd.DataFrame(ventas_mensuales)


def calcular_ventas_reales(bruto, descuento):
    return (bruto - descuento)*0.95


df_ventas['Comision_tarjeta'] = calcular_ventas_reales(
    df_ventas['Ventas_Brutas'], df_ventas['Descuento_Global'])

print(df_ventas)
