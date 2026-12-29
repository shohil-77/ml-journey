x = {
    "name" : "shohil",
    "age" : 19,
    "list" : [1 , 2, 3, 4]
}

# print(x.keys())
# print(x.items())
# print(x.values())

x.update({"name" : "shohil tanveer"})   # or

x["name"] = "shohilllllll"

x["course"] = "bsc ai ml"

print(x)
print(x.get("name33"))  # returns none if not in dict   # print(x["name33"]) gives error if not in dict 

x.pop("name")       
print(x)

x.popitem()    # removes the last item
print(x)
