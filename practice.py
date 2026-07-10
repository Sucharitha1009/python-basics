# for i in range(1,101):
#     print(i,end=',')
# for i in range(1,101):
#     if i%2==0:
#         print(i,end=',')
# for i in range(1,101):
#     if i%2==1:
#         print(i,end=',')
# ====sum of values====
# n=int(input("enter n value:"))
# s=0
# for i in range(1,n+1):
#     s+=i
# print(f'sum of {n} numbers is:',s)

# ====factorial of number====
# n=int(input("enter n value:"))
# f=1
# for i in range(1,n+1):
#     f*=i
# print(f'factorial of {n} is :',f)
# =====multiplication table=====
# n=int(input("enter n value:"))
# for i in range(1,11):
#     print(f'{n} * {i} =',n*i)
# =====factors of a number=====
# n=int(input("enter a number:"))
# for i in range(1,n+1):
#     if n%i==0:
#         print(i,end=',')
#====== prime or not ======
# n=int(input("enter n value"))
# c=0
# for i in range(1,n+1):
#     if n%i==0:
#         c+=1
# if c==2:
#     print("prime")
# else:
#     print("not prime")
# #prime numbers upto n 
# n = int(input("Enter a number: "))

# for i in range(2, n + 1):
#     c = 0
#     for j in range(1, i + 1):
#         if i % j == 0:
#             c += 1
#     if c == 2:
#         print(i, end=" ")

#===sum of digits in a number===
# n=input("enter a number")
# s=0
# for i in n:
#     s+=int(i)
# print(s)
#reverse a number
n = int(input("Enter a number: "))
temp = n
rev = 0
count = 0

# Count the number of digits
while temp > 0:
    count += 1
    temp = temp // 10

# Reverse using for loop
for i in range(count):
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10

print("Reverse =", rev)