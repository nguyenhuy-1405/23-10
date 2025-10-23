def solution(box):
    N = 10
    
    def find_one():
        for i in range(N):
            for j in range(N):
                if box[i][j] == 1:
                    return i, j
        return -1, -1

    def can_fill(i, j, k):
        if i + k > N or j + k > N:
            return False
        for x in range(i, i+k):
            for y in range(j, j+k):
                if box[x][y] != 1:
                    return False
        return True

    def fill(i, j, k, v):
        for x in range(i, i+k):
            for y in range(j, j+k):
                box[x][y] = v

    def dfs():
        i, j = find_one()
        if i == -1:
            return True
        max_k = 1
        while i+max_k < N and j+max_k < N and box[i+max_k][j+max_k] == 1:
            max_k += 1
        for k in range(max_k, 1, -1):
            if can_fill(i, j, k):
                fill(i, j, k, 0)
                if dfs():
                    return True
                fill(i, j, k, 1)
        return False

    if dfs():
        return 1
    else:
        return 0
