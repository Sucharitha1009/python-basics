for i in range(10):
    if i==3:
        continue
    else:
        print(i)

#nested for loop
#using len()
s="venkat is obessed with paparayudu"
d={}
for i in s.split():
    d[i]=len(i)
print(d)

d={}
for i in s.split():
    count=0
    for j in i:
        count+=1
    d[i]=count
print(d)

s="such@rith@!123@#!$"
for i in s:
    if "a"<=i<="z" or "A" <=i <= "Z" or "0"<=i<="9" or i==" ":
        continue
    else:
        print(i)