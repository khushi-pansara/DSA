import time
start = time.time()
arr = [2000000, 4000000, 6000000, 8000000, 14000000, 16000000]
target = 12000000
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

#execution time 0.0002446174621582031 seconds


