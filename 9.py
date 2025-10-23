def solution(arr, N, J):
    total = 0
    for i in range(N):
        total += arr[i]
    remain = J % total
    if remain == 0:
        return N
    for i in range(N):
        if remain <= arr[i]:
            return i + 1
        remain -= arr[i]
