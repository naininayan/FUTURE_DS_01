import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("Superstore.csv", encoding='latin1')
print(df.head())
print(df.info())
print(df.columns)

#Monthly revenue treand
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Month'] = df['Order Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales'].sum()
monthly_sales.plot(kind='line', title="Monthly Revenue Trend")
plt.xticks(rotation=45)
plt.show()

# print values
#top products

top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

print("Top Products:\n", top_products)
plt.figure(figsize=(10,6))
top_products.sort_values().plot(kind='barh', title="Top 10 Products")
plt.tight_layout()
plt.show()


# category earns the most money
category_sales = df.groupby('Category')['Sales'].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind='bar', title="Category Sales")
plt.xticks(rotation=0)
plt.show()



#Region Performance
region_sales = df.groupby('Region')['Sales'].sum()
plt.figure(figsize=(8,5))
region_sales.plot(kind='bar', title="Region Sales")
plt.xticks(rotation=0)
#plt.show()



#Sales vs Profit by Category
plt.figure(figsize=(8,5))
profit_sales = df.groupby('Category')[['Sales','Profit']].sum()
profit_sales.plot(kind='bar', title="Sales vs Profit by Category")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()




#saving outputs in folder "output"

import os
os.makedirs("outputs", exist_ok=True)

plt.tight_layout()
plt.savefig("outputs/revenue_trend.png")  # save first
plt.show()                               # then show

# Monthly Revenue Trend

fig, ax = plt.subplots(figsize=(10,6))

monthly_sales = df.groupby('Month')['Sales'].sum()
monthly_sales.plot(kind='line', ax=ax, title="Monthly Revenue Trend")

plt.xticks(rotation=45)
plt.tight_layout()

fig.savefig("outputs/revenue_trend.png")  # ✅ use fig.savefig
plt.show()



#Top product
fig, ax = plt.subplots(figsize=(10,6))

top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)
top_products.plot(kind='barh', ax=ax, title="Top 10 Products")

ax.invert_yaxis()
plt.tight_layout()

fig.savefig("outputs/top_products.png")
plt.show()



#Category
fig, ax = plt.subplots(figsize=(8,5))

category_sales = df.groupby('Category')['Sales'].sum()
category_sales.plot(kind='bar', ax=ax, title="Category Sales")

plt.xticks(rotation=0)
plt.tight_layout()
fig.savefig("outputs/category_sales.png")
plt.show()


#Region

fig, ax = plt.subplots(figsize=(8,5))

region_sales = df.groupby('Region')['Sales'].sum()
region_sales.plot(kind='bar', ax=ax, title="Region Sales")

plt.xticks(rotation=0)
plt.tight_layout()

fig.savefig("outputs/region_sales.png")
plt.show()



#Sales vs profits
fig, ax = plt.subplots(figsize=(8,5))

profit_sales = df.groupby('Category')[['Sales','Profit']].sum()
profit_sales.plot(kind='bar', ax=ax, title="Sales vs Profit")

plt.xticks(rotation=0)
plt.tight_layout()

fig.savefig("outputs/sales_vs_profit.png")
plt.show()