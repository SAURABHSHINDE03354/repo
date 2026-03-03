def selectionSort(arr):
    n = len(arr)
    for i in range(n-1):
        min_I = i
        for j in range(i+1,n):
            if arr[j]<arr[min_I]:
                min_I=j

        arr[min_I],arr[i]=arr[i],arr[min_I]
    return arr
a = [3,2,6,9,5,-1]
print(selectionSort(a))