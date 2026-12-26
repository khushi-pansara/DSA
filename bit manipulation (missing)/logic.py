def missing_number(arr, n):
    return n * (n + 1) // 2 - sum(arr)
if __name__ == "__main__":
    n = int(input("Enter N: "))
    arr = list(map(int, input("Enter array: ").split()))
    print(missing_number(arr, n))