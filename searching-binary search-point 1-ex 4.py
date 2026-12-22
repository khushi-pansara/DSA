import time
start = time.time()
arr = [1200000, 2500000, 4500000, 6500000, 8500000]
target = 6500000
low = 0
high = len(arr) - 1
while low < high:
    mid = (low + high) // 2
    if arr[mid] < target:
        low = mid + 1
    else:
        high = mid
print(low)
end = time.time()
print("execution time", end - start, "seconds")

#execution time 0.00019741058349609375 seconds 
