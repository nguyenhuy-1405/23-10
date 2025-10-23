def solution(N, M, area, C):
    grid = [[0]*(N+1) for _ in range(N+1)]
    for k in range(M):
        r1 = area[k][0]
        c1 = area[k][1]
        r2 = area[k][2]
        c2 = area[k][3]
        color = area[k][4]
        for i in range(r1, r2+1):
            for j in range(c1, c2+1):
                if grid[i][j] == 0:
                    grid[i][j] = color
                elif grid[i][j] != color and grid[i][j] != 3:
                    grid[i][j] = 3
    cnt = 0
    for i in range(1, N+1):
        for j in range(1, N+1):
            if grid[i][j] == C:
                cnt += 1
    return cnt


print(solution(10, 2, [[1,1,5,4,1],[2,3,6,6,2]], 3))  
print(solution(10, 2, [[1,1,5,4,1],[2,3,6,6,1]], 3))  
