def max_consecutive_ones(arr):
    count = maximum = 0
    for x in arr:
        if x == 1:
            count += 1
            maximum = max(maximum, count)
        else:
            count = 0
    return maximum
if __name__ == "__main__":
    arr = list(map(int, input("Enter array: ").split()))
    print(max_consecutive_ones(arr))