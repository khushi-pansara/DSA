def is_subset(a, b):
    from collections import Counter
    return not (Counter(a) - Counter(b))
if __name__ == "__main__":
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    print(is_subset(a, b))