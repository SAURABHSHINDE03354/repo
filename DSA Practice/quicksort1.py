def quickSort(arr, low ,high):
    
    if low<high:
        pi = partionS(arr,low,high)
        quickSort(arr,low,pi-1)
        quickSort(arr,pi+1,high)
    return arr

def partionS(arr,low ,high):
    pivot = arr[low]
    i =low
    j=high
    while i<j:
        while arr[i]<=pivot and i<high:
            i+=1
        while arr[j]>pivot and j>low:
            j-=1
        if (i<j):
            arr[i],arr[j]=arr[j],arr[i]
    arr[low],arr[j]=arr[j],arr[low]
    return j
arr =[4,-1,0,9,7,18, 11]
print(quickSort(arr,0,len(arr)-1))



