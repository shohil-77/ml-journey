import pandas as pd

x = pd.read_csv("employees.csv")

clean_table = x.copy()

clean_table["age"] = clean_table["age"].fillna(clean_table["age"].mean())

clean_table["salary"] = clean_table["salary"].fillna(clean_table["salary"].mean())

print(clean_table)

print(clean_table.isna().sum())