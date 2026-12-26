import pandas as pd

x = pd.read_csv("employees.csv")

clean_table = x.copy()

clean_table["age"] = clean_table["age"].fillna(clean_table["age"].mean())

clean_table["salary"] = clean_table["salary"].fillna(clean_table["salary"].mean())

a = clean_table[clean_table["salary"] >= 40000]
print(a)

b = clean_table[clean_table["Dept"] == "IT"]
print(b)

print(clean_table["salary"].max())