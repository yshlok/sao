Q.1 (q1.py):
1. Creates a simple binary dataset (XOR truth table: 2 inputs -> 1 binary output 0 or 1).
2. Builds a 2-layer Neural Network: Hidden layer with ReLU activation + Output layer with Sigmoid activation.
3. Trains with Adam & binary_crossentropy, prints accuracy, and outputs rounded binary predictions.

Q.2 (q2.py):
1. Loads Boston Housing dataset via fetch_openml and picks RM (average rooms) to predict Price.
2. Splits data 80/20 and fits a Simple Linear Regression straight line.
3. Prints R2 score, predicts price for 6.5 rooms, and plots data points with the red fitted line.
