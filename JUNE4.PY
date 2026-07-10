# s=input("enter a string:")
# i=0
# s1=""
# while i<len(s):
#     s1=s[i]+s1
#     i+=1
# # print(s1)
# if s==s1:
#     print("palindrome")
# else:
#     print("not palindrome")



# s=eval(input("enter a list"))
# i=0
# while i<len(s):
#     if type(s[i])==str and len(s[i])>3:
#         print(s[i])
#     i+=1



# d={}
# i=ord('a')   
# while i<=ord('z'):
#     d[chr(i)]=i
#     i+=1
# print(d)



# s=input("enter a string:")
# i=0
# sum=0
# while i<len(s):
#     if not s[i].isalnum():
#         sum+=ord(s[i])
#         print(ord(s[i]))
#     i+=1
# print(sum)



# s=eval(input("enter a tuple:"))
# i=0
# while i<len(s):
#     if type(s[i])==set and len(s[i])==2:
#         print(s[i])
#     i+=1
    



# s=eval(input("enter a list:"))
# i=0

# while i<len(s):
#     if type(s[i])==str:
#         rev=s[i][::-1]
#         if s[i]==rev:
#             print(s[i])
            
#     i+=1



# s=eval(input("enter a list:"))
# l=[]
# i=0
# while i<len(s):
#     if s[i] not in l:
#         l.append(s[i])
#     i+=1
# print(l)



# s=input("enter a string:")
# i=0
# l=[]
# c=0
# while i<len(s):
#     char=s[i]
#     if  not  (("a" <= char <= "z") or ( "A" <= char <= "Z") or ("0" <= char <= "9") or char==' '):
#         l.append(char)
#         c+=1
#     i+=1
# print(l) 
# print(c)
        
# n=int(input("enter a number:"))
# temp=n
# res=0
# while n!=0:
#     r=n%10
#     res=res*10 + r
#     n=n//10
# if res==temp:
#     print("palindrome")
# else:
#     print("not palindrome")
        
    
n=int(input("enter a number:"))
i=2
a=True
while i<n:
    if n%i==0:
        a=False
    i+=1
print(i)
if a and n>1:
    print("prime")
else:
    print("not prime")
        