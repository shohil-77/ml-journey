import pandas as pd

data = {
    "name" : ["shohil", "rahul", "mohit", "abhinav"],
    "age" : [18, 20, 23, 24],
    "marks" : [99, 60, 50, 63]
}

x = pd.DataFrame(data)

print(x)       # to view full table

print(x.head(2))  # to view first 2 rows of table ( In ml it is done first )

print(x.shape)      # it shows the shape of table (3 rows , 3 columns)

print(x.columns)    #column names

print(x.describe())    # give stats of min , max , mean

print(x["marks"])     # to view only one column

# basic filtering 

toppers = x[x["marks"]>= 90]
print(toppers)