def longestSum(arr,k):
    # dict = {}
    # sum =0
    # rem = 0
    # max1 = 0
    # for i in range(len(arr)):
    #     sum +=arr[i]
    #     if sum ==k:
    #         max1 = max(max1,i+1)
    #     rem = sum-k
        
    #     if rem in dict:
    #         max1 = max(max1,i-dict[rem])
    #     if sum not in dict:
    #         dict[sum]=i
    # return max1
    left = right =0
    sum = arr[0]
    maxlen =0
    n = len(arr)
    while right<n:
        
        while k<sum and left<=right:
            
            sum-=arr[left]
            left+=1
        if sum ==k:
                maxlen = max(maxlen,(right-left)+1)
        right+=1
        if right<n:
             sum+=arr[right]
    return maxlen
        
arr = [1,2,1,1,0,1,2,0,0,0]
print(longestSum(arr,3))
# Count subarrays with given sum
# 
        
    
    