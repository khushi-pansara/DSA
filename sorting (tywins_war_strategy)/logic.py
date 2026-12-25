def min_soldiers(arr, k):
    costs = []

    for x in arr:
        costs.append((k - x % k) % k)

    need = (len(arr) + 1) // 2

    costs.sort()

    return sum(costs[:need])


if __name__ == "__main__":
    n = int(input("Enter n: "))
    arr = list(map(int, input("Enter array: ").split()))
    k = int(input("Enter k: "))

    print(min_soldiers(arr, k))