def leftRotate(arr):
    # [1,2,3][2,3,1]
    left = arr[0]
    for i in range(len(arr)-1):
        arr[i]=arr[i+1]
    arr[len(arr)-1]=left
    return arr
arr= [1,3,4,5,6,8]
print(leftRotate(arr))
