Q.1 (q1.py):
1. Loads Google_Stock_Price_Train.csv (Open price) and scales prices between 0 and 1 using MinMaxScaler.
2. Builds 60-day sliding sequences where past 60 days predict the 61st day's stock price.
3. Trains a SimpleRNN neural network, predicts the next day's price, and prints Increasing or Decreasing vs today's price.

Q.2 (q2.py):
1. Loads house_price.csv, prints missing (null) counts with isnull().sum(), and removes null rows using dropna().
2. Takes Area as input (x) and Price as output (y), then splits 80% for training and 20% for testing.
3. Fits Simple Linear Regression (y = mx + c), prints MSE, R2 accuracy, and predicts price for 1500 sq.ft.
4. Plots actual house points and the red fitted regression line.
