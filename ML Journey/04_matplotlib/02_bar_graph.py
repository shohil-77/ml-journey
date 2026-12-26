import matplotlib.pyplot as plt

students = ["Shohil", "Rahul", "Neha", "Amit"]
marks = [75, 92, 85, 55]

plt.bar(students, marks)
plt.title("student mark comparison")
plt.xlabel("students")
plt.ylabel("marks")
plt.show()
