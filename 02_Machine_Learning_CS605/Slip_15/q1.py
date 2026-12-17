import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

data = {
    'Area': [1000, 1200, 1500, 1800, 2000, 2200, 2500, 2800, 3000, 3500],
    'Bedrooms': [2, 2, 3, 3, 3, 4, 4, 4, 5, 5],
    'Price': [200000, 240000, 300000, 360000, 400000, 440000, 500000, 560000, 600000, 700000]
}
df = pd.DataFrame(data)
avg = df['Price'].mean()
df['cls'] = np.where(df['Price'] > avg, 1, 0)

x = df[['Area', 'Bedrooms']]
y = df['cls']
sc = StandardScaler()
x = sc.fit_transform(x)

xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)
m = Sequential()
m.add(Dense(8, activation='relu', input_shape=(2,)))
m.add(Dense(4, activation='relu'))
m.add(Dense(1, activation='sigmoid'))

m.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
m.fit(xtr, ytr, epochs=50, batch_size=2, verbose=0)

loss, acc = m.evaluate(xte, yte)
print("acc:", acc)

p = m.predict(sc.transform([[2600, 4]]))
print("Above avg" if p[0][0] > 0.5 else "Below avg")
