def bubleSort(arr):
    n = len(arr)
    for i in range(n):
        swap = False
        for j in range(n-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swap = True
            print(arr,"sorting ...")
        print(arr,"cycle")
        if swap==False:
            break
    return arr

a = [3,2,6,9,5,2,5,5,-1]

print(bubleSort(a))
