def sum_subset_xors(arr):
    result = 0
    for x in arr:
        result |= x
    return result * (2 ** (len(arr) - 1)) if arr else 0
if __name__ == "__main__":
    arr = list(map(int, input("Enter array: ").split()))
    print(sum_subset_xors(arr))