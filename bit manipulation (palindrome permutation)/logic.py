def palindrome_permutation(s):
    odd = 0
    for ch in set(s):
        if s.count(ch) % 2:
            odd += 1
    return odd <= 1
if __name__ == "__main__":
    s = input("Enter string: ")
    print(palindrome_permutation(s))