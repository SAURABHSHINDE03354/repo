def leaders(arr):
    n = len(arr)
    leader = []
    leader.append(arr[n-1])
    for i in range(n-2,-1,-1):
        if arr[i]>leader[-1]:
            leader.append(arr[i])
    return leader
arr = [1,202,20,4,6,21,0]
print(leaders(arr))