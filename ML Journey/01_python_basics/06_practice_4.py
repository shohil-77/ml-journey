stock = {
    "apple": 10,
    "banana": 5,
    "mango": 8
}
x = input("Enter Name Of The Fruit :").lower()
if x in stock:
    print(stock[x])
else:
    print("Out Of Stock")