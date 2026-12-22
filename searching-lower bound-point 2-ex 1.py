import time
start = time.time()
arr = [2000000, 4000000, 6000000, 8000000, 10000000]
target = 5000000
low = 0
high = len(arr)
while low < high:
    mid = (low + high) // 2
    if arr[mid] < target:
        low = mid + 1
    else:
        high = mid
print(low)
end = time.time()
print("execution time", end - start, "seconds") 

#execution time 0.00013136863708496094 seconds
