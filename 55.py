def dublicate(str):
    result = ""
    for char in str:
        if char not in result:
            result += char
    return result

str="hello world"
print(dublicate(str))

def dublicate(lst):
    result = []
    for item in lst:
        if item not in result:
            result+= [item]
    return result
lst = [1, 2, 2, 3, 4, 4, 5]
print(dublicate(lst))

def dublicate(nums):
    if not nums:
        return 0

    j = 0  

    for i in range(1, len(nums)):
        if nums[i] != nums[j]:      
            j += 1
            nums[j] = nums[i]       

    return j + 1
nums = [1, 1, 2, 2, 3, 4]
length = dublicate(nums)
print(length)
print(nums[:length])

#define remove duplicate strings,lists, and numbers 
#
