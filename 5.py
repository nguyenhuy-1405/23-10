def solution(board):
    N = 5
    values = []

   
    for i in range(N):
        s = 0
        for j in range(N):
            s += board[i][j]
        values.append(s//N)

    
    for j in range(N):
        s = 0
        for i in range(N):
            s += board[i][j]
        values.append(s//N)

    
    s = 0
    for i in range(N):
        s += board[i][i]
    values.append(s//N)

    s = 0
    for i in range(N):
        s += board[i][N-1-i]
    values.append(s//N)

    max_v = values[0]
    min_v = values[0]
    for v in values:
        if v > max_v:
            max_v = v
        if v < min_v:
            min_v = v
    return max_v + min_v


print(solution([[25,11,82,61,34],[87,98,91,76,95],[44,2,39,57,65],[69,32,51,16,41],[94,27,74,37,9]])) 
