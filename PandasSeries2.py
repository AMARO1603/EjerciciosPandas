import pandas as pd

Calories = {"day1": 420, "day2": 300, "day3": 390}

# myvar = pd.Series(Calories)

myvar = pd.Series(Calories, index=["day1", "day2"])


print(myvar)
