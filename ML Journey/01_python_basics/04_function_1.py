def check_pass(mark):
    if mark >= 40:
        return "pass"
    else:
        return "fail"

y = int(input("Enter Your Marks :"))
x = check_pass(y)

print(x)
