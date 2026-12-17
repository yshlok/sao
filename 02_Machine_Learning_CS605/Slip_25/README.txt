Q.1 (q1.py):
1. Loads house_price.csv, drops null rows, and extracts Area (x) and Price (y).
2. Transforms Area into degree-3 polynomial features (x, x^2, x^3) and fits LinearRegression.
3. Prints R2 score and predicts the house price for 2000 sq.ft.

Q.2 (q2.py):
1. Creates a simple binary dataset (XOR truth table: 2 inputs -> 1 binary output 0 or 1).
2. Builds a 2-layer Neural Network: Hidden layer with ReLU activation + Output layer with Sigmoid activation.
3. Trains with Adam & binary_crossentropy, prints accuracy, and outputs rounded binary predictions.
