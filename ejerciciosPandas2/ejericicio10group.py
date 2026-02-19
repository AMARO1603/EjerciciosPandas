import pandas as pd

# Reporte de guardia en tajo abierto
guardia_mina = {
    'Turno': ['Día', 'Noche', 'Día', 'Noche', 'Día'],
    'Mineral_TM': [450, 600, 420, 580, 500],
    'Horas_Parada': [1.5, 0.5, 2.0, 0.0, 1.0]
}
df_mina = pd.DataFrame(guardia_mina)

reporte_mina = df_mina.groupby('Turno').agg({
    'Mineral_TM': 'sum',
    'Horas_Parada': 'max'
}).reset_index()

reporte_mina.columns = ['Turno', 'Total_Mineral_TM', 'Max_Horas']

print('Reporte Mina:\n', reporte_mina)
