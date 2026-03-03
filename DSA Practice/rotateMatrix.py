def rotateMatrix(arr):
    m =len(arr[0])
    n = len(arr)
    ans = [[0]*n for _ in range(m)]
    for i in range(n):
        for j in range(m):
           ans[j][((n-1)-i)] =arr[i][j]
    return ans

ans = [[1,2,3],[4,5,6],[7,8,9]]
print(rotateMatrix(ans))