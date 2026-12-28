def separate_chaining(arr, size):
    table = [[] for _ in range(size)]
    for x in arr:
        table[x % size].append(x)
    return table
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    size = int(input())
    print(separate_chaining(arr, size))