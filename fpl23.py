import pandas as pd

n = int(input())
data = []
for _ in range(n):
    name, m1, m2, m3, att = input().split()
    data.append([name, float(m1), float(m2), float(m3), float(att)])

df = pd.DataFrame(data, columns=['Name', 'Mark1', 'Mark2', 'Mark3', 'Attendance'])

# Average - unrounded hi rakhenge comparison ke liye
df['Average'] = (df['Mark1'] + df['Mark2'] + df['Mark3']) / 3

# Pass: har subject >= 40 aur attendance >= 75
df['Result'] = df.apply(lambda r: 'Pass' if (r['Mark1'] >= 40 and r['Mark2'] >= 40 and r['Mark3'] >= 40 and r['Attendance'] >= 75) else 'Fail', axis=1)

# Har student ka average
for _, r in df.iterrows():
    print(f"{r['Name']}: {r['Average']:.2f}")

# Class average
class_avg = df['Average'].mean()
print(f"Class Average: {class_avg:.2f}")

# Topper - tie me pehla wala
topper = df.loc[df['Average'].idxmax()]
print(f"Highest Average: {topper['Name']} {topper['Average']:.2f}")

# Pass count
pass_count = (df['Result'] == 'Pass').sum()
print(f"Pass Count: {pass_count}")

# Fail wale - original order me
failed = df[df['Result'] == 'Fail']['Name'].tolist()
if failed:
    print(f"Failed Students: {', '.join(failed)}")
else:
    print("Failed Students: None")

# Save CSV
df.to_csv('student_report.csv', index=False)

# --- SAMPLE 1: Topper Tie + Attendance Fail ---
# Input:
# 3
# Amit 80 80 80 80
# Rahul 80 80 80 70
# Priya 50 60 70 80
# Output:
# Amit: 80.00
# Rahul: 80.00
# Priya: 60.00
# Class Average: 73.33
# Highest Average: Amit 80.00
# Pass Count: 2
# Failed Students: Rahul
# student_report.csv:
# Name,Mark1,Mark2,Mark3,Attendance,Average,Result
# Amit,80.0,80.0,80.0,80.0,80.0,Pass
# Rahul,80.0,80.0,80.0,70.0,80.0,Fail
# Priya,50.0,60.0,70.0,80.0,60.0,Pass

# --- SAMPLE 2: Sab Pass -> None ---
# Input:
# 2
# A 90 90 90 90
# B 50 50 50 75
# Output:
# A: 90.00
# B: 50.00
# Class Average: 70.00
# Highest Average: A 90.00
# Pass Count: 2
# Failed Students: None

# --- SAMPLE 3: Marks se Fail ---
# Input:
# 2
# X 30 90 90 90
# Y 60 60 60 80
# Output:
# X: 70.00
# Y: 60.00
# Class Average: 65.00
# Highest Average: X 70.00
# Pass Count: 1
# Failed Students: X