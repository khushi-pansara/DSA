def union_sorted(a, b):
    return sorted(set(a + b))
if __name__ == "__main__":
    n = int(input())
    a = list(map(int, input().split()))
    m = int(input())
    b = list(map(int, input().split()))
    print(union_sorted(a, b))