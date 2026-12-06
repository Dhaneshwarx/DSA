nums=[1,2,3,4,5,6]
target=12
left=0
right=len(nums)-1
while left<right:
    total = nums[left]+ nums[right]
    if total == target:
        print(left,right)
        break
    elif total < target:
        left +=1
    elif total > target:
        right -=1
    else:
        print("not found")


