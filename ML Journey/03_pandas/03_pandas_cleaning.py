import pandas as pd
x = pd.read_csv("students.csv")
print("original data ......")
print(x)

print("missing values count.....")
print(x.isna().sum())

clean_drop = x.dropna()
print("after dropna rows deleted......")
print(clean_drop)

clean_fill = x.copy()
clean_fill["Study_Hours"] = clean_fill["Study_Hours"].fillna(clean_fill["Study_Hours"].mean())
clean_fill["Marks"] = clean_fill["Marks"].fillna(clean_fill["Marks"].mean())
print(clean_fill)