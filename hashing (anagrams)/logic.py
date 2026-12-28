def anagrams(s1, s2):
    return sorted(s1) == sorted(s2)
if __name__ == "__main__":
    s1 = input()
    s2 = input()
    print(anagrams(s1, s2))