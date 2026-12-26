import pandas as pd
import matplotlib.pyplot as plt

x = pd.read_csv("../03_pandas/employees.csv")

y = x.copy()

y["salary"] = y["salary"].fillna(y["salary"].mean())

plt.bar(y["name"], y["salary"])
plt.title("Employee Salary Comparison ")
plt.xlabel("name")
plt.ylabel("salary")
plt.show()