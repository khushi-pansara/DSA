import time
start = time.time()
arr = [100000, 2000000, 4000000, 6000000, 8000000]
target = 3000000
low = 0
high = len(arr) -1
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        print(mid)
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
print(low)
end = time.time()
print("execution time:", end - start, "seconds")            
