import pandas as pd

# Load the cleaned dataset
file_path = 'Trim Jul-Ago-Set06_Muestra_Cleaned.csv'
df = pd.read_csv(file_path)

# Dictionary to store potential meanings and value counts
analysis = {}

# Demographics
# Check logical columns for Sex, Age, Relation
cols_to_check = ['p203', 'p204', 'p207a', 'p208a', 'ocu200', 'ingtot', 'vivienda', 'hogar']
# Note: p208a logic varies, checking available p200 range columns from previous info
# Available columns from previous step: p203, p204, p207a, p208b1, p209a, ocu200, ingtot
cols_available = [c for c in ['p203', 'p204', 'p207a', 'p208b1', 'ocu200', 'ingtot', 'estrato'] if c in df.columns]

for col in cols_available:
    if df[col].dtype != 'object' and df[col].nunique() < 20:
        analysis[col] = df[col].value_counts().sort_index().to_dict()
    else:
        analysis[col] = df[col].describe().to_dict()

print(analysis)
