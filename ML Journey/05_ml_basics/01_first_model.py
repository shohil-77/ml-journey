from sklearn.linear_model import LinearRegression

X = [[1], [2], [3], [4]]     # Input (study hours)
y = [20,  40,  60,  80]      # Output (marks)

model = LinearRegression()
model.fit(X, y)

print(model.predict([[8]]))

print("Weight (w):", model.coef_)
print("Bias (b):", model.intercept_)