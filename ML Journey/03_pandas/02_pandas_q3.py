import pandas as pd

products = {
    "Item":  ["Pen", "Notebook", "Bottle", "Bag"],
    "Price": [10,    60,         150,      800],
    "Stock": [50,    30,         15,       5]
}

x = pd.DataFrame(products)

printable = x[x["Price"]>=100]
print(printable)

in_stock = x[x["Stock"]<20]
print(in_stock)