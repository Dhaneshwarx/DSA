#Merge sort
#Merge sort: break the list into tiny pieces, then join them back in order.
#divide and conquer algorithm.
'''
Only 2 steps

1. Break: cut the list in half, again and again, until every piece has just 1 number. A single number is already sorted.

2. Join: take two pieces, and build one sorted piece by always picking the smaller front number first. Keep joining until one list is left.

Tiny example: [4, 2]
Break: [4] and [2]
Join: which is smaller, 4 or 2? Take 2, then the 4 → [2, 4] 
'''

def merge_sort(arr):
    if len(arr)<=1:
        return arr

    mid=len(arr)//2
    left=merge_sort(arr[:mid])
    right=merge_sort(arr[mid:])
    result=[]
    i=j=0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i +=1
        else:
            result.append(right[j])
            j +=1

    while i < len(left):
        result.append(left[i])
        i+=1
    while j < len(right):
        result.append(right[j])
        j+=1
    return result
print(merge_sort([4,2,3,1]))
print(merge_sort([1,2,3]))
print(merge_sort([5,1,5,2]))
print(merge_sort([7]))
