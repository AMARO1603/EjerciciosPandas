import pandas as pd
import numpy as np

# Load the cleaned dataset
file_path = 'Trim Jul-Ago-Set06_Muestra_Cleaned.csv'
df = pd.read_csv(file_path)

# Create an Excel writer object
output_file = 'Analisis_Resultados.xlsx'
writer = pd.ExcelWriter(output_file, engine='openpyxl')

# --- Analysis 1: Income by Sex (p107) ---
# Assuming 1 = Male, 2 = Female based on typical coding, but keeping original labels
income_by_sex = df.groupby('p107')['ingtot'].describe()
income_by_sex.to_excel(writer, sheet_name='Ingresos por Sexo')

# --- Analysis 2: Income by Age Group (p108) ---
# Create age bins
bins = [0, 18, 30, 45, 60, 100]
labels = ['0-18', '19-30', '31-45', '46-60', '60+']
df['Grupo_Edad'] = pd.cut(df['p108'], bins=bins, labels=labels, right=False)

income_by_age = df.groupby('Grupo_Edad')['ingtot'].describe()
income_by_age.to_excel(writer, sheet_name='Ingresos por Edad')

# --- Analysis 3: Demographic Profile ---
# Count by Sex
demog_sex = df['p107'].value_counts().to_frame(name='Conteo')
demog_sex.to_excel(writer, sheet_name='Demografia Sexo')

# Count by Age Group
demog_age = df['Grupo_Edad'].value_counts().sort_index().to_frame(name='Conteo')
demog_age.to_excel(writer, sheet_name='Demografia Edad')

# --- Analysis 4: Household Size ---
# Group by household identifiers and count people
household_size = df.groupby(['vivienda', 'hogar'])['codperso'].count().reset_index()
household_size.rename(columns={'codperso': 'Personas_en_Hogar'}, inplace=True)

# Descriptive stats of household size
household_stats = household_size['Personas_en_Hogar'].describe().to_frame()
household_stats.to_excel(writer, sheet_name='Tamano Hogar Stats')

# Also save the raw household counts if needed, but stats are usually better for summary
# Let's add the top 20 largest households just for detail
household_size.sort_values(by='Personas_en_Hogar', ascending=False).head(20).to_excel(writer, sheet_name='Top 20 Hogares', index=False)

# --- Analysis 5: Income Percentage ---
total_people = len(df)
people_with_income = len(df[df['ingtot'] > 0])
people_no_income = len(df[(df['ingtot'] == 0) | (df['ingtot'].isna())])

income_dist = pd.DataFrame({
    'Categoria': ['Con Ingresos (>0)', 'Sin Ingresos (0 o NaN)'],
    'Cantidad': [people_with_income, people_no_income],
    'Porcentaje': [people_with_income/total_people * 100, people_no_income/total_people * 100]
})
income_dist.to_excel(writer, sheet_name='Distribucion Ingresos', index=False)

# Save the file
writer.close()
print(f"Analyses exported successfully to {output_file}")
