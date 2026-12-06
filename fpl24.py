import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
data = []
for _ in range(n):
    product, category, qty, price = input().split()
    data.append([product, category, int(qty), float(price)])

df = pd.DataFrame(data, columns=['Product', 'Category', 'Quantity', 'Price'])

# Revenue
df['Revenue'] = df['Quantity'] * df['Price']

# Total revenue
total = df['Revenue'].sum()
print(f"Total Revenue: {total:.2f}")

# Product-wise total, tie me alphabetically first
prod = df.groupby('Product')['Revenue'].sum().sort_index()
max_rev = prod.max()
top_product = prod[prod == max_rev].index[0]
print(f"Highest Revenue Product: {top_product} {max_rev:.2f}")

# Category-wise revenue, alphabetical order
cat = df.groupby('Category')['Revenue'].sum().sort_index()
for c, rev in cat.items():
    print(f"{c}: {rev:.2f}")

# Save category summary
cat_df = cat.reset_index()
cat_df.columns = ['Category', 'Revenue']
cat_df.to_csv('category_report.csv', index=False)

# Seaborn Bar Chart
plt.figure()
sns.barplot(x='Category', y='Revenue', data=cat_df, order=cat_df['Category'])
plt.title('Revenue by Category')
plt.xlabel('Category')
plt.ylabel('Revenue')
plt.savefig('category_sales.png')
plt.close()

print("Files saved: category_report.csv, category_sales.png")

# --- SAMPLE 1: Repeated product + Tie ---
# Input:
# 4
# Pen Stationery 10 5
# Pen Stationery 10 5
# Book Books 5 20
# Copy Books 10 10
# Output:
# Total Revenue: 300.00
# Highest Revenue Product: Book 100.00
# Books: 200.00
# Stationery: 100.00
# category_report.csv:
# Category,Revenue
# Books,200.0
# Stationery,100.0

# --- SAMPLE 2: Normal ---
# Input:
# 3
# A X 2 10
# B Y 3 10
# A X 1 10
# Output:
# Total Revenue: 60.00
# Highest Revenue Product: A 30.00
# X: 30.00
# Y: 30.00

# --- SAMPLE 3: Zero price ---
# Input:
# 2
# Free Gift 5 0
# Pen Stationery 2 10
# Output:
# Total Revenue: 20.00
# Highest Revenue Product: Pen 20.00
# Gift: 0.00
# Stationery: 20.00