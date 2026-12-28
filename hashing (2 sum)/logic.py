def two_sum(arr, target):
    seen = set()
    for x in arr:
        if target - x in seen:
            return True
        seen.add(x)
    return False
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    target = int(input())
    print(two_sum(arr, target))