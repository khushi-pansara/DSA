def mex_subarrays(arr, k):
    ans = []
    for i in range(len(arr) - k + 1):
        s = set(arr[i:i+k])
        mex = 0
        while mex in s:
            mex += 1
        ans.append(mex)
    return ans
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print(mex_subarrays(arr, k))