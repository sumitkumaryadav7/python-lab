import pandas as pd

n = int(input())
data = []

for _ in range(n):
    name, marks, attendance = input().split()
    data.append([name, int(marks), int(attendance)])

df = pd.DataFrame(data, columns=['Name', 'Marks', 'Attendance'])

# Filter: marks >= 60 and attendance >= 75
eligible = df[(df['Marks'] >= 60) & (df['Attendance'] >= 75)]

# Sort: Marks descending, Name A-Z on tie
eligible = eligible.sort_values(by=['Marks', 'Name'], ascending=[False, True])

if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))
    print(f"Total Eligible: {len(eligible)}")

# --- SAMPLE 1: Eligible students ---
# Input:
# 3
# Amit 80 90
# Rahul 50 80
# Priya 90 70
# Output:
# Name  Marks  Attendance
# Amit     80          90
# Total Eligible: 1

# --- SAMPLE 2: No Eligible Students ---
# Input:
# 2
# Amit 50 90
# Rahul 80 60
# Output:
# No Eligible Students

# --- SAMPLE 3: Tied Marks ---
# Input:
# 3
# Zara 80 90
# Amit 80 85
# Priya 70 90
# Output:
# Name  Marks  Attendance
# Amit     80          85
# Zara     80          90
# Priya    70          90
# Total Eligible: 3