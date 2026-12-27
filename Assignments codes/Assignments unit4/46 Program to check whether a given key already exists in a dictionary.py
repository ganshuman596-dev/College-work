'''46. Program to check whether a given key already exists in a dictionary'''

stu = {"Vishal":23, "Athrav":56, "Warad":48, "Soham":24, "Kartik":2, "Akhil":5}
stu_check = input("Enter the key you want to find: ")
if stu_check in stu.keys():
    print("Your input exists in the dictionary")
else:
    print("Your input doesn't exists in the dictionary")