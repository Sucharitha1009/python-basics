# l=[100,100,200,250,500,500,750,800,1000]
# b=1000
# o/p:[[200,800],[250,750],[500,500],[1000]]
l=[100,100,200,250,500,500,750,800,1000]
b=1000
def sum_items(l,b):
    l1=[]
    for i in l:
        if i==b:
            l1+=[[i]]
        for j in l:
            if  i+j==b:
                p=[i,j]
                if p not in l1 and [j,i] not in p:
                    l1+=[p]
    return l1
print(sum_items(l,b))

# i/p="hai guys this comming wednesday u have mock"
# o/p="iah syug siht gnimmoc yadsendew u evah kcom"
s='hai guys this comming wednesday u have mock'
def reverse_char(char):
    rev=''
    for i in char:
        rev=i+rev
    return rev

def reverse_str(s):
    char=''
    res=''
    for i in s:
        if i!=' ':
            char=char+i
        else:
            res=res+reverse_char(char)+' '
            char=''
    res=res+reverse_char(char)
    return res
print(reverse_str(s))

#i/p=['google.com','file.txt','yahoo.com','file2.txt']
#o/p={'com':['google.com','yahoo.com'] ,'txt':['file1.txt','file2.txt']}
l=['google.com','file.txt','yahoo.com','file2.txt']
def sep_file(l):
    d={'com':[],'txt':[]}
    for i in l:
        if '.com' in i:
            d['com']=d['com']+[i]  
        if '.txt' in i:
            d['txt']=d['txt']+[i]
    return d
print(sep_file(l))

#wap to extract all the uppercase char present inside the given string using all 4 typres of user defined function
# func with arg ,without return
# func without arg,with return
# func without arg,without return
# func with arg,with return

# func with arg ,without return
s='suCHARITHA'
def str(s):
    s1=''
    for i in s:
        if 'A'<=i<='Z':
            s1+=i
    print(s1)
str(s)

# func without arg,with return
def str():
    s='suCHARITHA'
    s1=''
    for i in s:
        if 'A'<=i<='Z':
            s1+=i
    return s1
print(str())        

# func without arg,without return
def str():
    s='suCHARITHA'
    s1=''
    for i in s:
        if 'A'<=i<='Z':
            s1+=i
    print(s1)
str()

# func with arg,with return
s='suCHARITHA'
def str(s):
    s1=''
    for i in s:
        if 'A'<=i<='Z':
            s1+=i
    return(s1)
print(str(s))
    
# wap to create a basic caluclator 
# where 4 funcs for cal 
# 1--> func for getting the inputs and run the infinite loop to run the call till user wish
def calci():
    s=input("enter the operation u need to perform(0,1,2,3,4):")
    i=0
    while i<len(s):
        if s[i]==0:
            break
        if s[i]==1:
            addition()
def addition():
    a=int(input())
    b=int(input())
    return a+b
calci()
    
    