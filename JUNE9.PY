#WAP TO PRINT PRIME VALUES
i=1
n=11
count=0
while i<=n:
    if n%i==0:
        count+=1
    i+=1
if count==2:
    print("prime")
else:
    print("not prime")
# the above code is not more efficient it takes many loops to get the o/p to get efficient code it is modified to
# the below code
i=2
while i<n:
    if n%i==0:
        print("not prime")
        break
    i+=1
else:
    print("prime")
# to print prime or not using for loop
for i in range(2,n):
    if n%2==0:
        print("not prime")
        break
else:
    print("not prime")
    