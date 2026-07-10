#s="a heart like ocean is full of gentleness"
#o/p:{'a':1,'hat':5,'lk':4,'oen':5,'i':2,'fl':4,'o':2,'gnlns':10}
# s="a heart like ocean is full of gentleness"
# s1=[]
# c=''
# for i in range(len(s)):
#     char=s[i]
#     if i%2==0 and char!=' ':
#         s1.append(char)
#         c=''
#     else:
#         c+=char
# s1.append(c)
# print(s1)
#         #print(s[i])
        
# s="a heart like ocean is full of gentleness"
# res=['']
# for i in s:
#     if i==' ':
#         res+=['']
#     else:
#         res[-1]+=i
# print(res)
# d={}
# for j in res:
#     st=''
#     k=0
#     while k<len(j):
#         if k%2==0:
#             st+=j[k]
#         k+=1
#     count=0
#     for m in j:
#         count+=1
#     d[st]=count
# print(d) 

s='aaaabbbaccbcded'
d={}
for i in s:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)
        
s='aaaabbbaccbcded'
o=''
for i in s:
    count=0
    if i not in o:
        o+=i
    for j in o:
        count=0
        