import pandas as pd
import numpy as np

data = {
    'Name': ['Amit', 'Rahul', 'Sneha', np.nan, 'Priya'],
    'Age': [23, np.nan, 21, 24, 22],
    'Salary': [25000, 30000, np.nan, 28000, 32000]
}
df = pd.DataFrame(data)
print(df.isnull().sum())

df = df.dropna()
print(df)
