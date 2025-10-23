def solution(arr, N):
    max_count = 0
    ans = 0
    for i in range(N):
        count = 0
        for j in range(N):
            if arr[i] == arr[j]:
                count += 1
        if count > max_count or (count == max_count and arr[i] > ans):
            max_count = count
            ans = arr[i]
    return ans


print(solution([1,2,3,4,4,5,6,7,7,8,9,9,9,9,10], 15))  
print(solution([1,1,4,4,8,8,8,8,9,9,9,9,1,4,4,4,5,3,2,2,1,4,8,7], 24)) 
print(solution([3,3,3,3,3,5,5,5,5,5,9,9,9,9,9,11,11,11,11,11], 20))  
