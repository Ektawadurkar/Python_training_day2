#WAP to remove duplicate characters

# name="prashantjha"
# s=[]
# for i in name:
#     if i not in s:
#         s.append(i)
# print(s)


# name="prashantjha"
# newname=""
# for i in name:
#     if i not in newname:
#         newname+=i
# print(newname)


# name="prashantjha"
# n=len(name)
# for i in range(n-1,-1,-1):
#     print(name[i],end=" ")


# name="radar"
# if name==name[::-1]:
#     print("Palindrome")
# else:
#     print("Not")



#vow-cons
# name="ekta"
# vow=0
# cons=0
# data=['a','e','i','u']
# for i in name:
#     if i in data:
#         vow+=1
#     else:
#         cons+=1
# print("count of vowels=",vow)
# print("Consonets",cons)

# v=['a','e','i','o','u']
# w=input("eNTER THE WORD WHERE WE WILL SEARCNH the vowels:")
# found=[]
# for i in w:
#     for i in v:
#         if i not in found:
#             found.append(i)
# print("Found vows=",found)
# print("Unique vows",len(found),"from word=",w)


g="gasgg54@#vscsd!s*"

s=['@','#','%','&','*',' ','!']
c=0
for i in g:
    if i in s:
        c+=1
print(c)




g="gasgg54@#vscsd!s*"

c=0
for i in g:
    if not i.isalpha() and not i.isdigit():
        c+=1
print(c)