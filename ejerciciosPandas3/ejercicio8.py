import pandas as pd
import numpy as np

# Load the dataset
file_path = 'Trim Jul-Ago-Set06_Muestra.csv'

# Read with more robust options
# skipinitialspace=True helps with spaces after delimiters
try:
    df = pd.read_csv(file_path, encoding='latin-1', skipinitialspace=True)
except UnicodeDecodeError:
    df = pd.read_csv(file_path, encoding='utf-8', skipinitialspace=True)

# 1. Replace empty strings or strings with only whitespace with NaN
df = df.replace(r'^\s*$', np.nan, regex=True)

# 2. Convert columns to appropriate types
# Try to convert every column to numeric. If it fails (contains real text), keep it as object.
for col in df.columns:
    try:
        # pd.to_numeric will convert valid numbers and turn "NaN" (from step 1) into proper NaNs
        # ignore errors=coerce for now to see if we can convert "safe" columns
        # Actually, using 'ignore' won't convert if there's even one NaN in an integer column (needs float), 
        # so 'coerce' is better but we need to check if we lose data.
        # Given the preview, most "object" columns are just numbers with spaces.
        
        # Check if column is object type
        if df[col].dtype == 'object':
            # convert to numeric, coercing errors to NaN
            df[col] = pd.to_numeric(df[col], errors='coerce')
    except Exception as e:
        print(f"Could not convert {col}: {e}")

# 3. Drop columns that are completely empty (all NaNs)
original_cols = df.shape[1]
df = df.dropna(axis=1, how='all')
print(f"Dropped {original_cols - df.shape[1]} completely empty columns.")

# 4. Drop rows that are completely empty (if any)
original_rows = df.shape[0]
df = df.dropna(axis=0, how='all')
print(f"Dropped {original_rows - df.shape[0]} completely empty rows.")

# 5. Reset index
df = df.reset_index(drop=True)

# 6. Show summary of cleaned data
print("\nCleaned Data Info:")
print(df.info())

print("\nMissing Values per column (Top 10):")
print(df.isnull().sum().sort_values(ascending=False).head(10))

# Save
output_path = 'Trim Jul-Ago-Set06_Muestra_Cleaned.csv'
df.to_csv(output_path, index=False)
print(f"\nSaved cleaned data to {output_path}")
