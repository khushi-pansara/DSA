def sort_ternary(arr):
    return sorted(arr)
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(sort_ternary(arr))