# s=eval(input("enter a dict:"))
# sum=0
# for i in s:
#     if type(i)==str and len(i)>3:
#         if type(s[i])==float:
#             sum+=s[i]
# print(sum)

# s=eval(input("enter a list:"))
# sum=0
# for i in range(len(s)):
#     if i%2==1  and s[i]%2==0:
#         sum+=s[i]
# print(sum)
        
# s="hi guys u have class on this sunday"
# s1=s.split()
# # print(s1)
# for i in s1:
#     print(f'{i}:',len(i))
    
# s=input("enter a string:")
# l=[]
# c=''
# for i in s:
#     if i==" ":
#         l.append(c)
#         c=''
#     else:
#         c+=i
# l.append(c)
# print(l)

    
s='hi welcome hello'
res=['']
for i in s:
    if i==' ':
        res+=[' ']
        print(res)
    else:
        res[-1]+=i
print(res)

# s=input("enter a string:")
# l=[]
# for i in range(len(s)):
#     if ord(s[i])%2==0:
#         l.append(s[i])
# print(l)

# s=input("enter a string:")
# res=""
# rev=""
# for i in range(len(s)):
#     if not ("a" <= s[i] <= "z" or "A"<= s[i] <= "Z" or "0" <= s[i] <= "9") :
#         # print(s[i])
#         res+=s[i]
# if len(res)==5:
#     print(res)
# else:
#     print(res[::-1])

# s=eval(input("enter a list:"))
# sum=0
# for i in s:
#     if type(i) in [int,float] and i%2==1:
#         sum+=i
# if sum%2==0:
#     print('square',sum**2)
# else:
#     print('cube',sum**3)
        
# s=input("enter a string:")
# d={'even':'','odd':''}
# for i in range(len(s)):
#     char=s[i]
#     if i%2==0:
#         d['even']+=s[i]
#     else:
#         d['odd']+=s[i]
# print(d)
        


# alphanum=input("enter a character:")
# if("A"<= alphanum <= "Z" or "a"<= alphanum <= "z"or "0"<= alphanum <= "9"):
#     print("it is not a spl char")
# else:
#     print("it is a spl char")

# s=input("enter a character:")
# if("a"<=s<="z"):
#     print("it is in lower case")
# else:
#     if("A"<= s <= "Z"):
#         print("it is uppercase")
#     else:
#         print("it is not an alp ")

# n=int(input("enter n value:"))
# i=1
# while i<(n+1):
#     print(i)
#     i+=1