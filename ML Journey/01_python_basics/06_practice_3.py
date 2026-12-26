def get_grade(marks):
    if marks >= 80:
        print("A Grade")
    elif marks >= 60:
        print("B Grade")
    elif marks >=40:
        print("C Grade")
    else:
        print("Fail")
    return marks

x = int(input("Enter Your Marks :"))
print(get_grade(x))









#  "A" if mark >= 80

# "B" if mark >= 60

# "C" if mark >= 40

# "Fail" otherwise 