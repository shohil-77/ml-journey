import pandas as pd

products = {
    "item" : ["pen", "notebook", "bottle", "bag"],
    "price" : [10, 60, 150, 800],
    "stock" : [50, 30, 15, 5]
}

x = pd.DataFrame(products)

print(x.shape)
print(x["item"])
print(x["price"].mean())