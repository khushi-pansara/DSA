from collections import deque
def first_negative(arr, k):
    q = deque()
    ans = []
    for i in range(len(arr)):
        if arr[i] < 0:
            q.append(i)
        if q and q[0] <= i-k:
            q.popleft()
        if i >= k-1:
            ans.append(arr[q[0]] if q else 0)
    return ans
if __name__ == "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    