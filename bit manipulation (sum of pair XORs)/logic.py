def sum_pair_xors(arr):
    total = 0
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            total += arr[i] ^ arr[j]
    return total
if __name__ == "__main__":
    arr = list(map(int, input("Enter array: ").split()))
    print(sum_pair_xors(arr))