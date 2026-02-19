import pandas as pd

df = pd.read_csv('Datos2.csv')

print(df.head())
print('---------------------------------')
print(df.tail())
print('---------------------------------')
print(df.info())
print('---------------------------------')
print(df.describe())
print('---------------------------------')
print(df.shape)
