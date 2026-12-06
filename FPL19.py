import numpy as np

n = int(input())
arr = np.array(list(map(int, input().split()))[:n])

print(f"Maximum: {np.max(arr)}")
print(f"Minimum: {np.min(arr)}")
print(f"Mean: {np.mean(arr):.2f}")
print(f"Elements at indices 1, 3, 5, ... : {arr[1::2]}")
print(f"Array after adding 5: {arr + 5}")

