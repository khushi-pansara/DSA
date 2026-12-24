def form_largest(arr):
    arr = list(map(str, arr))
    arr.sort(key=lambda x: x * 10, reverse=True)
    return ''.join(arr)


if __name__ == "__main__":
    arr = list(map(int, input("enter numbers: ").split()))
    print("largest number:", form_largest(arr))