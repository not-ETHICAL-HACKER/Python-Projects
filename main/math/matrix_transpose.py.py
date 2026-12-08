A = [
    [1,2,3],
    [4,5,6]
]
B = [
    [x for x in range(y,y+10)] for y in range(0,100,10)
]
print(B)

def transpose(M):
    N = []
    m = len(M)
    n = len(M[0])
    temp = []
    for i in range(m):
        for j in range(n):
            temp.append(M[i][j])
    for a in range(n):
        temp = []
        for b in range(m):
            print(a,b)
            temp.append(M[b][a])
        N.append(temp)
    print(N,M)
transpose(B)