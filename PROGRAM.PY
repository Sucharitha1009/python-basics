# s=eval(input("enter the list:"))
# for i in range(len(s)):
#     if i%2==0:
#         print(s[i])
# s=input()
# for i in range(len(s)):
    #  if i%2!=0:
#         print(s[i])
#
# s=eval(input("enter the list:"))
# i=0
# while i<len(s):
#     print(s[i])
#     i+=2
#-----odd character in a string without using slicing------
# s=input("enter a string:")
# i=1
# while i<len(s):
#     print(s[i])
#     i+=2

#-----FLOAT VALUES AT EVEN INDEX------
# s=eval(input("enter the list:"))
# i=0
# while i< len(s):
#     if type(s[i])==float:
#         print(s[i])
#     i+=2

#---- SUM OF INT VALUES IN TUPLE----
# t=eval(input("enter tuple:"))
# i=0
# sum=0
# while i<len(t):
#     if type(t[i])==int:
#         sum+=t[i]
#     i+=1
# print(sum)
        
#lower to upper without builtin 
#replace old string with new str wihtout replace
# s='malayalam'
# old_char='a'
# new_char='@'

s=eval(input("enter a list"))
i=0
while i<len(s):
    if type(s[i])==str and len(s[i])>3:
        print(s[i])
        i+=1
