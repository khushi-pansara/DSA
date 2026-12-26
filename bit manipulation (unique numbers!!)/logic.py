def unique_numbers(arr):
    xor = 0
    for x in arr:
        xor ^= x
    bit = xor & -xor
    a = b = 0
    for x in arr:
        if x & bit:
            a ^= x
        else:
            b ^= x
    return sorted([a, b])
if __name__ == "__main__":
    arr = list(map(int, input("Enter array: ").split()))
    print(*unique_numbers(arr))