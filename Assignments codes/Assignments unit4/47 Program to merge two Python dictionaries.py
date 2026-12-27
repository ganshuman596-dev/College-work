'''47. Program to merge two Python dictionaries'''

stu1 = {"Vishal":23, "Athrav":56, "Warad":48}
stu2 = {"Soham":24, "Kartik":2, "Akhil":5}
stu3 = {**stu1, **stu2}
print("Merged Dictionary:", stu3)