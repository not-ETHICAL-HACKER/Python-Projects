A = [
    [1,2,3],
    [4,5,6]
]
step = 5
B = [
    [x for x in range(y,y+step)] for y in range(0,step*step,step)
]
def transpose(M):
    N = []
    m = len(M)
    n = len(M[0])
    for a in range(n):
        temp = []
        for b in range(m):
            temp.append(M[b][a])
        N.append(temp)
    print(f"Original Matrix: \n{"\n".join(str(row) for row in M)}")
    print(f"Transposed Matrix: \n{"\n".join(str(row) for row in N)}")
    return N
transpose(transpose(A))