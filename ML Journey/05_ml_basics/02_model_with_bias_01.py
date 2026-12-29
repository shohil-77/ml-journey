from sklearn.linear_model import LinearRegression

x = [[1], [2], [3], [4]]
y = [25, 45, 65, 85]

model = LinearRegression()
model.fit(x, y)

print(model.predict([[5]]))

print("Weight (w):", model.coef_)
print("Bias (b):", model.intercept_)
