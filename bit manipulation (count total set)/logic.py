def count_total_set(n):
    return sum(bin(i).count('1') for i in range(1, n + 1))
if __name__ == "__main__":
    n = int(input("Enter number: "))
    print(count_total_set(n))