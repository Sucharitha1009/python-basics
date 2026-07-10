#-----INDEXING----
l=[100,'python',[True,False,['apple','banana',['red','green','blue'],[],[1,2,3,[10,20,30],4],'coding'],None]
,[2,5,7,8,['#','@','%',"&",['java','c','c++',['html','css','js']]]],'AI',
['morning','afternoon',['evening',['night',['sun','moon','stars']]]],999]
print(l[1])#python
print(l[2][2][1])#banana using +ve indexing
print(l[-5][-2][-5])#banana using -ve indexing
print(l[2][2][2][1])#green
print(l[-5][-2][-1])#coding
print(l[3][4][3])#&
print(l[-4][-1][-1][-1][-2])#css
print(l[5][0])#morning
print(l[-2][-1][-1][-1][-1])#stars
print(l[2][2][4][3][1])#20
print(l[-3])#AI

#-----SLICING------
data=[10,'apple',[1,2,3],25,'banana',[4,5],99,'python',[7,8,9],42,'orange',[10,20],75,'madam sir madam anthe',
[100,200,300],5,'AI',[11,22],88,'code']
print(data[0:6])#[10, 'apple', [1, 2, 3], 25, 'banana', [4, 5]]
print(data[4:13])#['banana', [4, 5], 99, 'python', [7, 8, 9], 42, 'orange', [10, 20], 75]
print(data[1::2])#['apple', 25, [4, 5], 'python', 42, [10, 20], 'madam sir madam anthe', 5, [11, 22], 'code']
print(data[::-1])#['code', 88, [11, 22], 'AI', 5, [100, 200, 300], 'madam sir madam anthe', 75, [10, 20], 'orange', 42, [7, 8, 9], 'python', 99, [4, 5], 'banana', 25, [1, 2, 3], 'apple', 10]
print(data[-5:])#[5, 'AI', [11, 22], 88, 'code']
print(data[4][2:])#nana