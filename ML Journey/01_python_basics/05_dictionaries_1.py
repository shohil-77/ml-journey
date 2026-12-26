contacts = {
    "rahul": "rahul@gmail.com",
    "amit": "amit@gmail.com",
    "neha": "neha@gmail.com"
}

x = input("Who Do You Want To Email :").lower()

if "rahul" in x:
    print(contacts["rahul"])
elif "amit" in x:
    print(contacts["amit"])
elif "neha" in x:
    print(contacts["neha"])
else:
    print("Contact Not Found")

    # It's Time Consuming 


if x in contacts:
    print(contacts[x])
else:
    print("Contact Not Found")