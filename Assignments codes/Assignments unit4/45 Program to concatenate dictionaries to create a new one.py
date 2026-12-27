'''45. Program to concatenate dictionaries to create a new one'''

dict1 = {"Vishal":23, "Athrav":56, "Warad":48}
dict2 = {"Soham":24, "Kartik":2, "Akhil":5}
dict3 = {**dict1, **dict2}
print("Concatenated dict:", dict3)