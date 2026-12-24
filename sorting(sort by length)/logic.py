def sort_by_length(arr):
    return sorted(arr, key=len)
if __name__ == "__main__":
    arr = input("enter word:").split()
    print(sort_by_length(arr))