import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
study_hours = [1.5, 2.0, 2.5, 3.0, 4.0]

plt.plot(days, study_hours, marker = "o")
plt.title("daily study track ")
plt.xlabel("Days")
plt.ylabel("Hours Studied ")
plt.grid(True)
plt.show()