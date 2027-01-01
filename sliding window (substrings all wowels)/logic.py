def count_substrings(s):
    vowels = "aeiou"
    last = {v: -1 for v in vowels}
    count = 0
    for i, ch in enumerate(s.lower()):
        if ch in last:
            last[ch] = i
        if all(last[v] != -1 for v in vowels):
            count += min(last.values()) + 1
    return count
if __name__ == "__main__":
    s = input().strip()
    print(count_substrings(s))