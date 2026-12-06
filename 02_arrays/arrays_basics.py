##Array: It is collection of data items of same type stored in contiguous memory locations.
# It is a data structure that can hold a fixed number of values of a single type.
#its is mixed memory or static memory.
#Always in order like number ,character, each value takes (4 byte)

##Operation: Four operation:
# *access ,*insert, *delete, *search
# its use index to access the elements of array.

#access: O(1).
#insert: O(n-i) where i is the index of insertion (n= size of array and i= index of insertion)insert at last it will take O(1) time.
#delete: O(n-i) where i is the index of deletion (n= size of array and i= index of deletion) delete at last it will take O(1) time.
#search: O(n) where n is the size of array.

## Array
    # Sytnax-> array('typecode', [elements])

# three types to create array:

#import array

#arr=array.array('i', [1, 2, 3, 4, 5])  # Creating an array of integers
#print(arr)


#import array as a
#arr = a.array('i', [1, 2, 3, 4, 5])  
#print(arr)

#from array import *    (in this method we can access array directly without using array name)


from array import * 

#access
arr = [1, 2, 3, 4, 5,]
print(arr[2:])  #accessing the element at index 2

#insert
arr.insert(0,6)
print(arr)  #inserting the element 6 at index 0

#delete
arr.pop(0)  ## if i didn't give any index it will delete the last element of array.
print(arr)  #deleting the element at index 0

#search
a=3
for i in range(0,len(arr)):
    if arr[i]==a:
        print(i)
        break