import pandas as pd

data = {
    "calories": [420, 380, 390],

    "duration": [50, 40, 45]
}

df = pd.DataFrame(data)

print(df)
# Localizar fila
print(df.loc[0])
print(df.loc[[0, 1]])
