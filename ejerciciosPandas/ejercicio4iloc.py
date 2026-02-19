import pandas as pd

data = {
    'A': [10, 20, 30],
    'B': [40, 50, 60],
    'C': [70, 80, 90]
}

df = pd.DataFrame(data)

resultado = df.iloc[0:1, 0:2]

print('El resultado es el siguiente:\n', resultado)
