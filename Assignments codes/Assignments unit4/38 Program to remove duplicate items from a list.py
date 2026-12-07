# 38. Program to remove duplicate items from a list

k = int(input("Enter how many items you want in your list: "))
og_list = []
for i in range(1, k+1):
    item = input(f"Enter the item number {i}: ")
    og_list.append(item)
seg_list = [i for i in og_list]
for i in og_list:
    while seg_list.count(i)>1:
        seg_list.remove(i)
print("Segerated list:", seg_list)