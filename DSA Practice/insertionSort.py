def insertionSort(arr):
    n= len(arr)
    for i in range(n-1):
        key = arr[i+1]
        for j in range (i,-1,-1):
            if arr[j]>key:
                arr[j+1]=arr[j]
                arr[j]=key
        print(arr,"cycle")
    return arr

a = [3,2,6,9,5,-1]
print(insertionSort(a))