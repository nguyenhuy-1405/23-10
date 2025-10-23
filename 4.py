def solution(arr, N, M):
    max_sum = 0
    min_sum = 1000000
    for i in range(N - M + 1):
        total = 0
        for j in range(M):
            total += arr[i+j]
        if total > max_sum:
            max_sum = total
        if total < min_sum:
            min_sum = total
    return max_sum - min_sum


print(solution([3,1,1,4,5,9], 6, 3))  
print(solution([3,1,1,4,5,9], 6, 2))  
print(solution([1,2,3,4,5,6], 6, 4)) 
