'''44. Program to sort (ascending and descending) a dictionary by value'''

stu = {"Vishal":23, "Athrav":56, "Warad":48}
asce_dict = dict(sorted(stu.items(), key=lambda x:x[1]))
dsce_dict = dict(sorted(stu.items(), key=lambda x:x[1], reverse=True))
print("Ascending Dict:", asce_dict)
print("Descending Dict:", dsce_dict)