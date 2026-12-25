def sort_binary(arr):
    return sorted(arr)
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(sort_binary(arr))