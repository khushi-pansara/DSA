def binary_palindrome(n):
    b = bin(n)[2:]
    return b == b[::-1]
if __name__ == "__main__":
    n = int(input("Enter number: "))
    print(binary_palindrome(n))