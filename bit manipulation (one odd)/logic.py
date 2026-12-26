def one_odd(arr):
    result = 0
    for x in arr:
        result ^= x
    return result
if __name__ == "__main__":
    arr = list(map(int, input("Enter array: ").split()))
    print(one_odd(arr))