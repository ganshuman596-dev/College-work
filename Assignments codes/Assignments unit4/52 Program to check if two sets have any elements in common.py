'''52. Program to check if two sets have any elements in common.'''

stu1 = {"Anshuman", "Anshul", "Arav", "Viraj"}
stu2 = {"Sarthak", "Anshul", "Raman", "Anshuman"}
result = stu1.isdisjoint(stu2)
if result:
    print("Both sets have all different elements!")
else:
    print("Botm sets have some same elements!")