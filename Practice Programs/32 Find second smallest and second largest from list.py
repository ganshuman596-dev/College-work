'''32. Write a python program to find the second largest and and second
   smallest distinct numbers in a list without using sort(), min() and max() function.'''

nums = [34, 45, 67, 78, 32, 45]
largest = nums[0]
for i in nums:
    if i>largest:
        largest = i
nums.remove(largest)
sec_largest = nums[0]
for i in nums:
    if i>sec_largest:
        sec_largest = i

smallest = nums[0]
for i in nums:
    if i<smallest:
        smallest = i
nums.remove(smallest)
sec_smallest = nums[0]
for i in nums:
    if i<sec_smallest:
        sec_smallest = i
print("Second Largest:", sec_largest)
print("Second Smallest", sec_smallest)