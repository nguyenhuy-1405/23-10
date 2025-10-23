def solution(watering_can, N, M):
    grid = [[0]*N for _ in range(N)]
    for i in range(M):
        x = watering_can[i][0]
        y = watering_can[i][1]
        p = watering_can[i][2]
        for d in range(-p, p+1):
            if 0 <= x + d < N:
                grid[x+d][y] = 1
            if 0 <= y + d < N:
                grid[x][y+d] = 1
    cnt = 0
    for i in range(N):
        for j in range(N):
            if grid[i][j] == 0:
                cnt += 1
    return cnt


print(solution([[2,2,2],[0,0,1]], 5, 2))
