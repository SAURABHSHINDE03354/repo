def secLargest(arr):
    n= len(arr)
    lar = arr[0]
    seclar = -1 
    for i in range(n):
        if arr[i]>lar:
            seclar=lar
            lar = arr[i]
        elif arr[i]<lar and arr[i]>seclar:
            seclar=arr[i]
    return seclar

    # for i in range(n):
    #     if arr[i]>lar:
    #         lar=arr[i]

    # secLar= -1
    # for i in range(n):
    #     if arr[i]>secLar and arr[i]!=lar:
    #         secLar=arr[i]
    # return secLar
arr=[5555,1,3,5,6,7,2,2326,545,5445,22,0]
print(secLargest(arr))