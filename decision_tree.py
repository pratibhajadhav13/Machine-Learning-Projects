from sklearn.tree import DecisionTreeClassifier

# Training data
X = [[0, 0], [1, 1]]
y = [0, 1]

model = DecisionTreeClassifier()
model.fit(X, y)

prediction = model.predict([[2, 2]])

print("Prediction:", prediction)
