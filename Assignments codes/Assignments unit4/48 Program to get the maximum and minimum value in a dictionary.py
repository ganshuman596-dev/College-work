'''48. Program to get the maximum and minimum value in a dictionary'''

stu = {"Vishal":23, "Athrav":56, "Warad":48, "Soham":24, "Kartik":2, "Akhil":2}
max_value = list(stu.values())[0]
min_value = list(stu.values())[0]
for value in stu.values():
    if value > max_value:
        max_value = value
    if value < min_value:
        min_value = value
max_values = [i for i in list(stu.items()) if max_value in i]
min_values = [i for i in list(stu.items()) if min_value in i]
print("Maximum values:")
for i in max_values:
    print(f'{i[0]}-{i[1]}')
print("Minimum values:")
for i in min_values:
    print(f'{i[0]}-{i[1]}')