import pandas as pd

n = int(input())
data = []
for _ in range(n):
    cat, val = input().split()
    data.append([cat, val])

df = pd.DataFrame(data, columns=['Category', 'Value'])

# Convert to numeric, NA -> NaN
df['Value'] = pd.to_numeric(df['Value'], errors='coerce')

# Count missing
missing = int(df['Value'].isna().sum())
print(f"Missing values filled: {missing}")

# Fill with mean of its own category
df['Value'] = df['Value'].fillna(df.groupby('Category')['Value'].transform('mean'))

# Average per category, alphabetical order, 2 decimal
avg = df.groupby('Category')['Value'].mean().sort_index()
for cat, val in avg.items():
    print(f"{cat}: {val:.2f}")

# Save cleaned file
df.to_csv('cleaned_data.csv', index=False)

# --- SAMPLE 1: With missing values ---
# Input:
# 4
# A 10
# A NA
# B 20
# B 30
# Output:
# Missing values filled: 1
# A: 10.00
# B: 25.00
# cleaned_data.csv:
# Category,Value
# A,10.0
# A,10.0
# B,20.0
# B,30.0

# --- SAMPLE 2: Multiple categories ---
# Input:
# 5
# X NA
# X 40
# Y 10
# Y NA
# Y 30
# Output:
# Missing values filled: 2
# X: 40.00
# Y: 20.00
# cleaned_data.csv:
# Category,Value
# X,40.0
# X,40.0
# Y,10.0
# Y,20.0
# Y,30.0

# --- SAMPLE 3: No missing values ---
# Input:
# 3
# A 10
# B 20
# B 30
# Output:
# Missing values filled: 0
# A: 10.00
# B: 25.00
# cleaned_data.csv:
# Category,Value
# A,10.0
# B,20.0
# B,30.0