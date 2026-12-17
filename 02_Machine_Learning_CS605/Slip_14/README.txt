Q.1 (q1.py):
1. Loads MNIST handwritten digits (28x28 grayscale images, 0-9) and normalizes pixels to 0..1.
2. Builds a CNN (Conv2D -> MaxPooling2D -> Flatten -> Dense ReLU -> Dense 10 Softmax) and trains for 3 epochs.
3. Prints test accuracy, predicts the digit in a test image, and displays that digit image with matplotlib.

Q.2 (q2.py):
1. Creates a small custom DataFrame containing intentional missing (np.nan) values in Age and Salary.
2. Uses df.isnull().sum() to count and display how many null values exist in each column.
3. Removes every row containing a null value using df.dropna() and prints the cleaned dataset.
