def solution(arr, N):
    visit = [0]*N
    min_cost = 999999

    def backtrack(start, cur, cost, count):
        nonlocal min_cost
        if count == N:
            cost += arr[cur][start]
            if cost < min_cost:
                min_cost = cost
            return
        for i in range(N):
            if visit[i] == 0 and i != start:
                visit[i] = 1
                backtrack(start, i, cost + arr[cur][i], count + 1)
                visit[i] = 0

    visit[0] = 1
    backtrack(0, 0, 0, 1)
    return min_cost

# Test
print(solution([[0,25,7,56,12],[4,0,31,88,45],[62,19,0,71,23],[95,36,51,0,44],[16,41,66,73,0]], 5))  # 143
print(solution([[0,11,24,98,46],[53,0,29,62,75],[82,36,0,5,18],[42,54,33,0,21],[9,54,92,86,0]], 5))  # 75
print(solution([[0,18,34,22],[48,0,55,61],[18,7,0,15],[71,86,94,0]], 4))  # 159
