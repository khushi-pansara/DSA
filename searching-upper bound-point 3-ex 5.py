import time
start = time.time()
arr = [5, 10, 15, 20, 25, 30, 35, 40]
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

#execution time 0.00022840499877929688 seconds
         