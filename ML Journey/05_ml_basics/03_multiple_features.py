from sklearn.linear_model import LinearRegression

# [rooms, area_in_100sqft]
X = [
    [1, 5],    # 1 room, 500 sqft
    [2, 8],    # 2 rooms, 800 sqft
    [3, 12],   # 3 rooms, 1200 sqft
    [4, 15],   # 4 rooms, 1500 sqft
]
y = [20, 35, 52, 68]   # Price in Lakhs

model = LinearRegression()
model.fit(X, y)

print(model.predict([[3, 10]]))

print('Weight (w):', model.coef_)
print("Bias (b):", model.intercept_)