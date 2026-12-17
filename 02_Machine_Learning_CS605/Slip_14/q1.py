import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.datasets import mnist
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense

(xtr, ytr), (xte, yte) = mnist.load_data()
xtr = xtr.reshape(-1, 28, 28, 1) / 255.0
xte = xte.reshape(-1, 28, 28, 1) / 255.0

m = Sequential()
m.add(Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1)))
m.add(MaxPooling2D((2,2)))
m.add(Flatten())
m.add(Dense(64, activation='relu'))
m.add(Dense(10, activation='softmax'))

m.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
m.fit(xtr, ytr, epochs=3, batch_size=64)

loss, acc = m.evaluate(xte, yte)
print("acc:", acc)

d = np.argmax(m.predict(xte[0:1]))
print("actual:", yte[0], "pred:", d)
plt.imshow(xte[0].reshape(28, 28), cmap='gray')
plt.show()
