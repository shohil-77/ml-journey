import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5, 6]
scores = [45, 55, 65, 78, 88, 95]

plt.scatter(hours, scores)
plt.title("study hours vs exam score")
plt.xlabel("hours studied")
plt.ylabel("score")
plt.grid(True)
plt.show()