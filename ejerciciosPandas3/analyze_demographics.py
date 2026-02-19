import pandas as pd

# Load the cleaned dataset
file_path = 'Trim Jul-Ago-Set06_Muestra_Cleaned.csv'
df = pd.read_csv(file_path)

# Dictionary to store potential meanings and value counts
analysis = {}

cols_to_check = ['p103', 'p104', 'p107', 'p108', 'p105', 'p106']
for col in cols_to_check:
    if col in df.columns:
        analysis[col] = df[col].value_counts().sort_index().to_dict()

print(analysis)
