def merge(arr, left, mid, right):
    n1=left-mid+1
    n2 =right-mid
    arr1 = [0]*n1
    arr2 = [0]*n2
    for i in range(n1):
        arr1[i] = arr[left+i]
    for j in range(n2):
        arr2[j]=arr[mid+1+j]
     
    i =0
    j =0
    k =left
    while i<n1 and j<n2:
        if arr1[i]<=arr2[j]:
            arr[k]=arr1[i]
            i+=1
        else:
            arr[k]=arr2[j]
            j+=1
        k+=1
    while i<n1:
        arr[k]=arr1[i]
        i+=1
        k+=1
    while j<n2:
        arr[k]=arr2[j]
        j+=1
        k+=1

def mergeSort(arr,left ,right):
    if right>left:
        mid=(left+right)//2
        mergeSort(arr,left,mid)
        mergeSort(arr,mid+1,right)
        merge(arr,left ,mid ,right)

    return arr
# def merge(arr, left, mid, right):
#     n1 = mid - left + 1
#     n2 = right - mid

#     # Create temp arrays
#     L = [0] * n1
#     R = [0] * n2

#     # Copy data to temp arrays L[] and R[]
#     for i in range(n1):
#         L[i] = arr[left + i]
#     for j in range(n2):
#         R[j] = arr[mid + 1 + j]
        
#     i = 0  
#     j = 0  
#     k = left  

#     # Merge the temp arrays back
#     # into arr[left..right]
#     while i < n1 and j < n2:
#         if L[i] <= R[j]:
#             arr[k] = L[i]
#             i += 1
#         else:
#             arr[k] = R[j]
#             j += 1
#         k += 1

#     # Copy the remaining elements of L[],
#     # if there are any
#     while i < n1:
#         arr[k] = L[i]
#         i += 1
#         k += 1

#     # Copy the remaining elements of R[], 
#     # if there are any
#     while j < n2:
#         arr[k] = R[j]
#         j += 1
#         k += 1

# def mergeSort(arr, left, right):
#     if left < right:
#         mid = (left + right) // 2

#         mergeSort(arr, left, mid)
#         mergeSort(arr, mid + 1, right)
#         merge(arr, left, mid, right)
    return arr

a = [3,2,6,9,5,-1]
print(mergeSort(a,0,5))
