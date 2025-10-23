def solution(arr, N, M):
    for i in range(N - 1):
        min_idx = i
        for j in range(i + 1, N):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    
    total = 0
    for i in range(1, N):  
        if i % M == 0:
            total += arr[i]
    return total


print(solution([4,2,1,3,9,5,6], 7, 3))  
print(solution([7,6,5,4,3,2,1], 7, 3))  
print(solution([8,6,3,3,4,1,5,7], 8, 2))  
