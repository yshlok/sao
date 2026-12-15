# Q.2 (c) Print current time 10 times with an interval of 10 seconds
import time
from datetime import datetime

for i in range(1, 11):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Reading {i}/10: Current Time = {now}")
    if i < 10:
        time.sleep(10)
