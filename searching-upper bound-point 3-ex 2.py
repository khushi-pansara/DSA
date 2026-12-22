import time
start = time.time()
arr = [500000, 1500000, 2500000, 3500000, 4500000, 5500000]
target = 2500000
low = 0
high = len(arr)
while low < high:
    mid = (low + high) // 2
    if arr[mid] <= target:
        low = mid + 1
    else:
        high = mid
print(low)
end = time.time()
print("execution time", end - start, "seconds")

#execution time 0.00014519691467285156 seconds