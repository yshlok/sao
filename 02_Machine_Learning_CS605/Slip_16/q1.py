import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

x = np.array([[0,0], [0,1], [1,0], [1,1]])
y = np.array([[0], [1], [1], [0]])

m = Sequential()
m.add(Dense(8, activation='relu', input_shape=(2,)))
m.add(Dense(1, activation='sigmoid'))

m.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
m.fit(x, y, epochs=300, verbose=0)

loss, acc = m.evaluate(x, y, verbose=0)
print("acc:", acc)
print(np.round(m.predict(x)))
