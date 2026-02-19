import pandas as pd

a = [1, 7, 2]

myvar = pd.Series(a)

print(myvar[0])


b = [1, 7, 2]

myvar2 = pd.Series(b, index=["x", "y", "z"])

print(myvar2)

print(myvar2["y"])
