def candy_cost(arr, k):
    arr.sort()
    n = len(arr)

    minimum = sum(arr[:n // (k + 1) + (n % (k + 1) > 0)])
    maximum = sum(arr[n - (n + k) // (k + 1):])

    return [minimum, maximum]


if __name__ == "__main__":
    n = int(input("Enter n: "))
    arr = list(map(int, input("Enter prices: ").split()))
    k = int(input("Enter k: "))

    print(candy_cost(arr, k))