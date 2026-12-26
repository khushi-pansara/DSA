def subarray_xors(arr):
    total = 0
    for i in range(len(arr)):
        xor = 0
        for j in range(i, len(arr)):
            xor ^= arr[j]
            total += xor
    return total
if __name__ == "__main__":
    arr = list(map(int, input("Enter array: ").split()))
    print(subarray_xors(arr))