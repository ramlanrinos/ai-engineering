import tensorflow as tf
import numpy as np

# Training data
X = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([2, 4, 6, 8, 10], dtype=float)

# Create a neural network
#   Sequential: Creates a neural network where layers are arranged in sequence.
#   Dense: Creates a fully connected layer.
#   units=1: The layer has one neuron.
#   input_shape=[1]: Each input contains one number.
model = tf.keras.Sequential([
    tf.keras.layers.Dense(units=1, input_shape=[1])
])

# Configure the training process
#   optimizer="sgd": Uses an optimization algorithm called Stochastic Gradient Descent to update the model's weights.
model.compile(
    optimizer="sgd",
    loss="mean_squared_error"
)

# Train the neural network
#   epochs=500 means the model processes the training dataset 500 times.
#   verbose=0 hides the training progress output.
model.fit(X, y, epochs=500, verbose=0)

# Make a prediction
prediction = model.predict(np.array([6.0]))

print("Prediction:", prediction[0][0])
