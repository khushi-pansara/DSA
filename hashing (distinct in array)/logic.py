def distinct_in_array(arr):
    return len(set(arr))
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    print(distinct_in_array(arr))