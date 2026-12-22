import time
start = time.time()
arr = [3000000, 5000000, 7000000, 9000000]
target = 3000000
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

#execution time 0.00023484230041503906 seconds


