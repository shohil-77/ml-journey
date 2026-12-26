import matplotlib.pyplot as plt

overs = [1, 2, 3, 4, 5, 6]
runs  = [6, 12, 8, 15, 10, 18]

plt.plot(overs, runs, marker="o", color="green")
plt.title("Runs Per Over ")
plt.xlabel("overs")
plt.ylabel("runs")
plt.grid(True)
plt.show()