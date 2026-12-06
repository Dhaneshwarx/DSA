#searching algorithms:  
#linear search and binary search.

#linear search:. It has a time complexity of O(n) and O(1) for space complexity. 
#eg:

"""

array =[1,2,3,4,5]
x=31
for i in range(0,len(array)):
    if array[i]==x:
        print(i)
        break
        
else:
    print("x not present in the array")

 """

#Binary search :

#left and right pointers are used in binary search.
#first we have find the mid value of the array.
#we have do the process until taget value is found or left pointer is less than or equal to right pointer.

def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1      # target is on the right half
        else:
            right = mid - 1     # target is on the left half
    return -1