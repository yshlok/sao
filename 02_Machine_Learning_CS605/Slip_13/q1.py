import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, SimpleRNN

df = pd.read_csv("Google_Stock_Price_Train.csv")
ds = df.iloc[:, 1:2].values

sc = MinMaxScaler()
ds_s = sc.fit_transform(ds)

xtr, ytr = [], []
for i in range(60, len(ds_s)):
    xtr.append(ds_s[i-60:i, 0])
    ytr.append(ds_s[i, 0])
xtr, ytr = np.array(xtr), np.array(ytr)
xtr = xtr.reshape((xtr.shape[0], xtr.shape[1], 1))

m = Sequential()
m.add(SimpleRNN(50, input_shape=(60, 1)))
m.add(Dense(1))
m.compile(optimizer='adam', loss='mse')
m.fit(xtr, ytr, epochs=10, batch_size=32)

last = ds_s[-60:].reshape((1, 60, 1))
pred = sc.inverse_transform(m.predict(last))[0][0]
print("today:", ds[-1][0], "next:", pred)
if pred > ds[-1][0]:
    print("Increasing")
else:
    print("Decreasing")
