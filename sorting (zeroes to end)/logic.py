def zeroes_to_end(arr):
    return [x for x in arr if x != 0] + [0] * arr.count(0)
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    print(zeroes_to_end(arr))