import time
start = time.time()
arr = [1000000, 3000000, 5000000, 7000000, 9000000]
target = 6000000
low = 0
high = len(arr) - 1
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

#execution time: 0.00018286705017089844 seconds