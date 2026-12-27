# marks = {1:23, 2:4}
# print(marks)
# print(marks.get(2))

#41
# marks = {1:23, 2:4}
# print(marks.values())

# 42
# marks = {1:23, 2:4}
# print(marks.keys())

# 43
# marks = {1:23, 2:4}
# marks.update({3:43})
# marks.pop(2)
# print(marks)

# 44
# marks = {1:23, 2:4, 3:21}
# sorted_asce = dict(sorted(marks.items(), key=lambda x:x[1]))
# sorted_dsce = dict(sorted(marks.items(), key=lambda x:x[1], reverse=True))
# print(sorted_asce)
# print(sorted_dsce)

# 45
# marks = {1:23, 2:4, 3:21}
# marks2 = {4:23, 5:4, 6:21}
# marks3 = {**marks, **marks2}
# print(marks3)

# 46
# marks = {1:23, 2:4, 3:21}
# if 1 in marks:
#     print("Exists")
# else:
#     print("Dosen't exists")

# 47
# marks = {1:23, 2:4, 3:21}
# marks2 = {4:23, 5:4, 6:21}
# marks.update(marks2)
# print(marks)

# 48
# stu = {1:23, 2:4, 3:21}
# print(max(stu.values()))
# print(min(stu.values()))

# 
# colors = ["red", "orange", "blue"]
# colors = tuple(colors)
# print(colors)
# colors = list(colors)
# print(colors)

# 
# k = [1, 2, 3]
# v = [23, 45, 56]
# kv = dict(zip(k, v))
# print(kv)

# 
# squares = [x**2 for x in range(5)]
# print(squares)

# 
# even = [i for i in range(1,21) if i%2==0]
# print(even)

# 
# apps = [1, 2, 3, 5, 6, 7, 7]
# apps = set(apps)
# print(apps)

# 
# print((lambda x, y: x*y)(4, 5))
# print((lambda s: s.upper())("pfe"))

# 
# price = lambda p, r=10: p-p*r/100
# print(price(2000))
# print(2000, 25)

# 
# nums = [1, 2, 3, 4, 5]
# squares = list(map(lambda x: x*x, nums))
# print(squares)

# 
# nums = [1, 2, 3, 4, 5, 6, 7, 8]
# evens = list(filter(lambda x: x%2==0, nums))
# print(evens)

# 
# words = ["python", "is", "fun", "language"]
# result = sorted(words, key=lambda w: len(w))
# print(result)

# 
# def operations(a, b):
#     return a+b, a-b, a*b, a/b
# add, sub, mul, div = operations(12, 4)
# print(add, sub, mul, div)

# 
# def min_max(a, b, c):
#     return min(a, b, c), max(a, b, c)

# lo, hi = min_max(15, 42, 7)
# print("Min =", lo)
# print("Max =", hi)

# 9
# def rectangle(l, w):
#     return l*w, 2*(l+w)
# area, perimeter = rectangle(10, 5)
# print("Area =", area)
# print("Perimeter =", perimeter)

# 10
# def count_letters(text):
#     vowels = 0
#     consonants = 0
#     for ch in text.lower():
#         if ch in "aeiou":
#             vowels += 1
#         else:
#             consonants += 1
#     return vowels, consonants
# v, c = count_letters("Python Programming")
# print("Vowels =", v)
# print("Consonants =", c)

# 11
# def divide(a, b):
#     return a//b, a%b

# q, _ = divide(17, 5)
# print("Quotient =", q)
# print("Remainder =", divide(17, 5)[1])