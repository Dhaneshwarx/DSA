#sorting
#make unsorted array to sorted array
#take two adjacent elements and compare them if they are in wrong order swap them
#Bubble sort:

arr=[1,11,10,5,2]
n=len(arr)

#for loop

for i in range(n-1):
    for j in range(n-1-i):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
print(arr)

#while loop
i=0 
while i < n-1:
    j=0
    while j < n-1 -i:
        if arr[j] > arr[j+1]:
            arr[j],arr[j+1]= arr[j+1],arr[j]

        j += 1
    i += 1

print(arr)

