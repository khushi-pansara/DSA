def search_insert_position():
    nums = list(map(int, input("Enter sorted numbers: ").split()))
    target = int(input("Enter target: "))
    
    low = 0
    high = len(nums) - 1
    
    while low <= high:
        mid = (low + high) // 2
        
        if nums[mid] == target:
            print("Output:", mid)
            return
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
            
    print("Output:", low)