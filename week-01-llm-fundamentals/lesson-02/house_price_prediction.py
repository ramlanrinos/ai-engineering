# Import the Linear Regression algorithm
from sklearn.linear_model import LinearRegression

# Training data (house sizes)
# Each value represents the size of a house in square feet
X = [[1000], [1500], [2000], [2500]]

# Correct house prices
y = [100000, 150000, 200000, 250000]

# Create the machine learning model
model = LinearRegression()

# Train the model using our data
model.fit(X, y)

# Give a new house size
new_house = [[1800]]

# Predict the house price
prediction = model.predict(new_house)

# Display the prediction
print("Predicted house price:", prediction[0])
