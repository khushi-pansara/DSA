def sort_by_set_bits(arr):
    return sorted(arr, key=lambda x: (-bin(x).count('1'), x))
if __name__ == "__main__":
    arr = list(map(int, input("Enter array: ").split()))
    print(sort_by_set_bits(arr))