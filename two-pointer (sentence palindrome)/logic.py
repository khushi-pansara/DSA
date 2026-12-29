def sentence_palindrome(s):
    s = ''.join(c.lower() for c in s if c.isalnum())
    return s == s[::-1]
if __name__ == "__main__":
    s = input()
    print(sentence_palindrome(s))