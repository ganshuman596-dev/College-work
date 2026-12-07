'''36.Program to Find all Numbers in a Range which are Perfect Squares and Sum of all Digits 
      in the Number is Less than 10.'''

start = int(input("Enter the start of range(bigger than 0):"))
end = int(input("Enter the end of range(bigger than 0):"))
finalist = []
for num in range(start, end+1):
    if int(num**0.5)*int(num**0.5) == num:
        sum = 0
        temp = num
        while temp>0:
            sum = sum + (temp%10)
            temp = temp // 10
        if sum<10:
            finalist.append(num)
print("Segregrated numbers:", finalist if len(finalist)!=0 else "No such number!")
