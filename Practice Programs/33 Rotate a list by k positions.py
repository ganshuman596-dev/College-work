'''33. Write a python program to rotate a list to the right by k positions without creating another
  list.'''

nums = list(input("Enter the elements of the list: ").split())
k = int(input("Enter the value of k: "))
for _ in range(k):
    x = nums.pop(-1)
    nums = [x] + nums
print(nums)
