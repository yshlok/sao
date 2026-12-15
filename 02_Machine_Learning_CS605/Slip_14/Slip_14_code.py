# %% [markdown]
# # ML Slip 14 (CS-605-MJP)
# - **Q.1:** Create CNN model and train on MNIST handwritten digit dataset (`from tensorflow.keras.datasets import mnist`), predict digit from a test image.
# - **Q.2:** Find all null values in your own dataset and remove them.

# %%
# Q.1: CNN on MNIST Handwritten Digit Dataset
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.datasets import mnist
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense

(X_train, y_train), (X_test, y_test) = mnist.load_data()

# Normalize pixel values (0..1) and reshape to (28, 28, 1)
X_train = X_train.reshape(-1, 28, 28, 1) / 255.0
X_test = X_test.reshape(-1, 28, 28, 1) / 255.0

model = Sequential([
    Conv2D(32, (3, 3), activation="relu", input_shape=(28, 28, 1)),
    MaxPooling2D((2, 2)),
    Flatten(),
    Dense(64, activation="relu"),
    Dense(10, activation="softmax")
])

model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.fit(X_train[:10000], y_train[:10000], epochs=3, batch_size=64, validation_split=0.1)

loss, acc = model.evaluate(X_test[:2000], y_test[:2000], verbose=0)
print(f"Test Accuracy: {acc * 100:.2f}%")

# Predict a given handwritten digit image from test set
idx = 0
pred_digit = np.argmax(model.predict(X_test[idx:idx+1], verbose=0))
print(f"Actual Digit: {y_test[idx]} | Predicted Digit: {pred_digit}")

plt.imshow(X_test[idx].reshape(28, 28), cmap="gray")
plt.title(f"Predicted: {pred_digit} (Actual: {y_test[idx]})")
plt.axis("off")
plt.show()

# %%
# Q.2: Create Own Dataset, Find All Null Values and Remove Them
import pandas as pd

df = pd.DataFrame({
    "Name":  ["Amit", "Neha", "Raj", "Priya", "Kiran"],
    "Age":   [21, np.nan, 23, 22, np.nan],
    "Marks": [85, 90, np.nan, 88, 92]
})

print("Original Dataset:\n", df)
print("\nNull values count per column:\n", df.isnull().sum())

df_clean = df.dropna()
print("\nDataset AFTER removing null values:\n", df_clean)
