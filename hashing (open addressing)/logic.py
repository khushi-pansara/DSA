def open_addressing(arr, size):
    table = [None] * size
    for x in arr:
        i = x % size
        while table[i] is not None:
            if table[i] == x:
                break
            i = (i + 1) % size
        else:
            table[i] = x
    return table
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    size = int(input())
    print(open_addressing(arr, size))