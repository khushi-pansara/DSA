import time
start = time.time()
arr = [5, 15, 25, 35, 45, 55, 65]
target = 25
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

#execution time 0.0002071857452392578 seconds
