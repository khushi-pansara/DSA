def wave_form(arr):
    for i in range(0, len(arr) - 1, 2):
        arr[i], arr[i + 1] = arr[i + 1], arr[i]
    return arr
def main():
    n = int(input("enter number of elements:"))
    arr = list(map(int, input("enter list n numbers:").split()))
    print("wave form:", wave_form(arr))
if __name__=="__main__":
    main()               