def three_sum(a):
    a.sort()
    ans = set()
    for i in range(len(a)-2):
        l, r = i+1, len(a)-1
        while l < r:
            s = a[i]+a[l]+a[r]
            if s == 0:
                ans.add((a[i],a[l],a[r]))
                l += 1
                r -= 1
            elif s < 0:
                l += 1
            else:
                r -= 1
    return [list(x) for x in sorted(ans)]
if __name__ == "__main__":
    a = list(map(int,input().split()))
    print(three_sum(a))