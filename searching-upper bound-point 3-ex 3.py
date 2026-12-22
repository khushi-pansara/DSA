import time
start = time.time()
arr = [1000000, 3000000, 5000000, 7000000, 9000000, 11000000, 13000000]
target = 7000000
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

#execution time 0.0002884864807128906 seconds