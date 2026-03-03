def maxSubArray(arr):
    n = len(arr)
    MinInt = -10^5
    currSum = arr[0]
    start = 0
    end = 0
    for i in range(1,n):
        if arr[i]>currSum+arr[i]:
            currSum = arr[i]
            start = i
            end = i
        else:
            currSum = currSum+arr[i]
        print("curr, min",currSum,MinInt)    
        if MinInt<currSum:
            MinInt = currSum
            end = i
    arr1 = [0]*((end-start)+1)
    k =0
    for i in range(start,end+1):
        arr1[k]=arr[i]
        k+=1
    return arr1
arr = [-1,2,-1,4,-2,-5]
print(maxSubArray(arr))
