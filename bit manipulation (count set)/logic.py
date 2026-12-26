def count_set(n):
    return bin(n).count('1')
if __name__ == "__main__":
    n = int(input("Enter number: "))
    print(count_set(n))