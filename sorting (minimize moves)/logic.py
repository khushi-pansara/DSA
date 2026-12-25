def minimize_moves(arr):
    arr.sort()
    return arr[-1] - arr[0]
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(minimize_moves(arr))