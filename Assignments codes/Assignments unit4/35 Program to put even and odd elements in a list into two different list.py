#Program to put even and odd elements in a list into two different list

nums = [2, 35, 65, 58, 98]
odds = []
evens = []
for num in nums:
    if num%2==0:
        evens.append(num)
    else:
        odds.append(num)
print("Evens:",evens if len(evens)!=0 else "No evens!")
print("Odds:",odds if len(odds)!=0 else "No odds!")