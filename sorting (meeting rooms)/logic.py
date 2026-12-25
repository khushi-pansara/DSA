def meeting_rooms(arr):
    arr.sort()
    for i in range(1, len(arr)):
        if arr[i][0] < arr[i-1][1]:
            return False
    return True
if __name__ == "__main__":
    n = int(input())
    arr = [list(map(int, input().split())) for _ in range(n)]
    print(meeting_rooms(arr))