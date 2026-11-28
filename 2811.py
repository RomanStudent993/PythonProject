### Задачи:

# 1 задача

# a = input()
#
# for i in range(len(a)):
#     s = len(a) // (i+1)
#     if a[:i+1:] * s == a:
#         b = a[:i+1:]
#         print(b)
#         break

#==================================================

# 2 задача

# a = input()
#
# leny = len(a) // 3
#
# b = a[:leny:]
# c = a[leny:len(a)-leny]
# d = a[len(a)-leny:]
#
# print(d+b+c)

#==================================================

# 3 задача

# a = input()
# K = int(input())
#
# print(a[::-K])

#==================================================

# 4 задача

# a = input()
# word = ""
#
# for i in range(len(a)):
#     if i % 2 == 0:
#         b = a[i:i+2]
#         word = b + word
# print(word)

#==================================================

# 5 задача

# a = input() # aaaa
# b = input() # aa
# c = 0
#
# for i in range(len(a)):
#     if a[i:len(b)+i] == b:
#         c += 1
# print(c)

#==================================================

# 6 задача

# a = input() # паровоз
# b = input() # пароход
# if len(a) > len(b):
#     c = b
# else:
#     c = a
# result = 0
#
# for i in range(len(c)+1):
#     if a[:i] == b[:i]:
#         result = i
# print(result)

#==================================================

# 7 задача

# a = input()
# result = 0
#
# for i in range(len(a)-1):
#     if a[:i] == a[len(a)-i:]:
#         result = i
# print(result)

#==================================================

# 8 задача

# a = input()
# a = a[::-1]
# result = ""
#
# for i in range(0, len(a), 2):
#     result += a[i:i+2] + "-"
#
# print(result[::-1][1:])

#==================================================

# 9 задача

# a = input()
# K = int(input())
# b = ""
#
# for i in range(K):
#     b += a[i::K]
#
# print(b)
