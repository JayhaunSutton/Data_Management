from pathlib import Path
import csv
from datetime import datetime

import matplotlib.pyplot as plt


path = Path('class_assignments/OHUR.csv')
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_row = next(reader)
for index, column_header in enumerate(header_row):
    print(index, column_header)
print(header_row)
print('------')

year, rate = [], []
for row in reader:
    current_date = datetime.strptime(row[0], "%Y-%m-%d")
    year.append(current_date)
    rates = float(row[1])
    rate.append(rates)


print(rate)



plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(year, rate, color='blue')


ax.set_title("Unemployment in Ohio (by Month): 1976 - 2022", fontsize=24)
ax.set_xlabel('Year', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel('Unemployment rate', fontsize=16)
ax.tick_params(labelsize=16)


plt.show()
