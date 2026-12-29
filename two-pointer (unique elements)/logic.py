def unique_elements(arr):
    return list(dict.fromkeys(arr))
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    print(unique_elements(arr))