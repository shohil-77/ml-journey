import pandas as pd

products = {
    "Item":  ["Pen", "Notebook", "Bottle", "Bag"],
    "Price": [10,    60,         150,      800],
    "Stock": [50,    30,         15,       5]
}

x = pd.DataFrame(products)
print(x.iloc[0])
print(x.iloc[-1])
print(x.iloc[2])
