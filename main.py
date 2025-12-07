import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

df.dropna()

df.fillna(0, inplace=True)

df.drop_duplicates()

df['date'] = pd.to_datetime(df['date'])
df['revenue'] = df['quantity'] * df['price']

monthly = df.groupby(df['date'].dt.to_period('M'))['revenue'].sum()

plt.figure(figsize=(10, 5))
monthly.plot(kind='line', marker='o')

plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)

plt.show()

product_totals = df.groupby('product')['revenue'].sum()

plt.figure(figsize=(10, 5))
product_totals.plot(kind='bar')

plt.title("Total Amount (Revenue) per Product")
plt.xlabel("Product")
plt.ylabel("Total Revenue")
plt.xticks(rotation=0)

plt.show()



