def gcd(a, b):
    while b != 0:
        r = a % b
        a = b
        b = r
    return a

def solution(arr, N):
    g = 0
    for i in range(N):
        a = arr[i][0]
        b = arr[i][1]
        pair_g = gcd(a, b)
        if g == 0:
            g = pair_g
        else:
            g = gcd(g, pair_g)
    return g


print(solution([[15,20],[36,48],[12,7],[121,44],[39,65]], 5))  
print(solution([[356,78],[154,122],[38,190],[44,188],[365,245]], 5))  
