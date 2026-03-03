# def uniOfArray(nums1,nums2):
#     # set1= set()
#     # for i in range(len(arr1)):
#     #     set1.add(arr1[i])
#     # for j in range(len(arr2)):
#     #     set1.add(arr2[j])
#     # arr3 = [0]*len(set1)
#     # for k in range(len(arr3)):

#     #     arr3[k]=set1.pop()

#     # return arr3
    
#     nums3 = []
#     i = 0
#     j = 0
#     while i < len(nums1) and j < len(nums2):
#         if len(nums3) == 0 or (nums1[i] != nums3[-1] and nums1[i] <=nums2[j]):
#             nums3.append(nums1[i])
#             i += 1
#         elif len(nums3) == 0 or (nums2[j] != nums3[-1] and nums2[j] < nums1[i]):
#             nums3.append(nums2[j])
#             j += 1
#     while i < len(nums1):
#         if len(nums3) == 0 or nums1[i] != nums3[-1]:
#             nums3.append(nums1[i])
#         i += 1
#     while j < len(nums2):
#         if len(nums3) == 0 or nums2[j] != nums3[-1]:
#             nums3.append(nums2[j])
#         j += 1
#     while j<len(nums2):
#         if nums2[j]!=nums3[-1]:

#             nums3.append(nums2[j])
#         j+=1
# arr1 = [1,2,2,3,4,5,5]
# arr2 = [2,3,3,4,4,6,7]
# print(uniOfArray(arr1,arr2))
# Python
def uniOfArray(nums1, nums2):
    nums3 = []
    i = 0
    j = 0
    while i < len(nums1) and j < len(nums2):
        if len(nums3) == 0 or (nums1[i] != nums3[-1] and nums1[i] <= nums2[j]):
            nums3.append(nums1[i])
            i += 1
        elif len(nums3) == 0 or (nums2[j] != nums3[-1] and nums2[j] < nums1[i]):
            nums3.append(nums2[j])
            j += 1
        else:
            if nums1[i] == nums2[j]:
                i += 1
                j += 1
    while i < len(nums1):
        if len(nums3) == 0 or nums1[i] != nums3[-1]:
            nums3.append(nums1[i])
        i += 1
    while j < len(nums2):
        if len(nums3) == 0 or nums2[j] != nums3[-1]:
            nums3.append(nums2[j])
        j += 1
    return nums3

arr1 = [1,2,2,3,4,5,5]
arr2 = [2,3,3,4,4,6,7]
print(uniOfArray(arr1, arr2))