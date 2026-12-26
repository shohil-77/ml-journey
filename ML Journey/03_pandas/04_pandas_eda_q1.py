import pandas as pd

x = pd.read_csv("employees.csv")
print(x.shape)

print(x.isna().sum())

print(x.dropna())   # missing data row not print

