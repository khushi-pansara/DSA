import time
start = time.time()
arr = [ 1500000, 3500000, 5500000, 7500000, 9500000]
target = 4000000
low = 0
high = len(arr)
while low < high:
    mid = (low + high)// 2
    if arr[mid] < target:
        low = mid + 1
    else:
        high = mid
print(low)
end = time.time()
print("execution time", end - start, "seconds")

#execution time 0.00011515617370605469 seconds

