def max_water(a):
    l, r = 0, len(a)-1
    ans = 0
    while l < r:
        ans = max(ans, min(a[l],a[r])*(r-l))
        if a[l] < a[r]:
            l += 1
        else:
            r -= 1
    return ans
if __name__ == "__main__":
    a = list(map(int,input().split()))
    print(max_water(a))