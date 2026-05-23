#import libraries
import pandas as pd
import matplotlib.pyplot as plt

#load dataset
df=pd.read_csv("Cleaned_Dataset.csv")


print(df['total_price'].mean())
print(df['total_price'].median())
print(df['total_price'].count())
print(df['total_price'].min())
print(df['total_price'].max())
print(df['total_price'].std())

print(df['payment_method'].value_counts())
print(df['order_status'].value_counts())
print(df['referral_source'].value_counts())

df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.to_period('M')

monthly_sales = df.groupby('month')['total_price'].sum()
print(monthly_sales)

product_sales = df.groupby('product')['total_price'].sum().sort_values(ascending=False)
print(product_sales)

customer_sales = df.groupby('customer_id')['total_price'].sum().sort_values(ascending=False)
print(customer_sales.head(10))

payment_sales = df.groupby('payment_method')['total_price'].sum()
print(payment_sales)

status_counts = df['order_status'].value_counts()
print(status_counts)

referral_sales = df.groupby('referral_source')['total_price'].sum()
print(referral_sales)

Q1 = df['total_price'].quantile(0.25)
Q3 = df['total_price'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df['total_price'] < lower_bound) |
              (df['total_price'] > upper_bound)]

print(outliers)
print("Number of outliers:", outliers.shape[0])

print(df['total_price'].describe())

correlation = df[['quantity', 'unit_price', 'items_in_cart', 'total_price']].corr()
print(correlation)

df['total_price'].hist(bins=30)
plt.xlabel('total_price')
plt.ylabel('Frequency')
plt.title('Distribution of total_price')
plt.show()

plt.boxplot(df['total_price'])
plt.title('Boxplot of total_price')
plt.show()

plt.scatter(df['quantity'], df['total_price'])
plt.xlabel('quantity')
plt.ylabel('total_price')
plt.title('quantity vs total_price')
plt.show()

