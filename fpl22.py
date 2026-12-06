import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
data = []
for _ in range(n):
    label, sales = input().split()
    data.append([label, float(sales)])

df = pd.DataFrame(data, columns=['Label', 'Sales'])

# Total and highest - tie me pehla wala
total = df['Sales'].sum()
max_row = df.loc[df['Sales'].idxmax()]

print(f"Total Sales: {total:.2f}")
print(f"Highest Sales: {max_row['Label']} {max_row['Sales']:.2f}")

# 1. Matplotlib Line Chart
plt.figure()
plt.plot(df['Label'], df['Sales'], marker='o')
plt.title('Sales Over Labels')
plt.xlabel('Label')
plt.ylabel('Sales')
plt.savefig('sales_line.png')
plt.close()

# 2. Seaborn Bar Chart
plt.figure()
sns.barplot(x='Label', y='Sales', data=df, order=df['Label'])
plt.title('Sales by Label')
plt.xlabel('Label')
plt.ylabel('Sales')
plt.savefig('sales_bar.png')
plt.close()

print("Charts saved: sales_line.png, sales_bar.png")

# --- SAMPLE 1 ---
# Input:
# 3
# Jan 100
# Feb 200.5
# Mar 150
# Output:
# Total Sales: 450.50
# Highest Sales: Feb 200.50
# Charts saved: sales_line.png, sales_bar.png

# --- SAMPLE 2: Tie - pehla wala ---
# Input:
# 3
# A 100
# B 100
# C 50
# Output:
# Total Sales: 250.00
# Highest Sales: A 100.00
# Charts saved: sales_line.png, sales_bar.png

# --- SAMPLE 3 ---
# Input:
# 2
# Q1 0
# Q2 10.25
# Output:
# Total Sales: 10.25
# Highest Sales: Q2 10.25
# Charts saved: sales_line.png, sales_bar.png