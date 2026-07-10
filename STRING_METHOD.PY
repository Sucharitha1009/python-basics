#INDEX
s='may13'
print(s.index('a'))#1
s='Main Tera Main Tera'
print(s.index('Tera'))#5
s='email@test.com'
print(s.index('@'))#5
s='Python123'
print(s.index('3'))#8
s=' I love coding'
print(s.index('love'))#3

#rindex
s=' may13'
print(s.rindex('a'))#2
s='Main Tera Main Tera'
print(s.rindex('i'))#12
s='111223'
print(s.rindex('1'))#2
s='cat dog cat'
print(s.rindex('cat'))#8
s='experience'
print(s.rindex('e'))#9

#FIND
s='I like python programming'
print(s.find('python'))#7
s='bike bus train'
print(s.find('car'))#-1
s='user@gmail.com'
print(s.find('@'))#4
s='Today is Monday'
print(s.find('day'))#2
s='apple'
print(s.find('z'))#-1

#rfind
s='america'
print(s.rfind('a'))#6
s="This is my island"
print(s.rfind('is'))#11
s='1234577'
print(s.rfind('7'))#6
s='go and go again'
print(s.rfind('go'))#7
s='connection'
print(s.rfind('n'))#9

#replace
s='apple juice'
print(s.replace('apple','mango'))
s='python is fun'
print(s.replace(' ','-'))
s='may 13'
print(s.replace('a','@'))
s='Happy New Year 2024'
print(s.replace('2024','2025'))
s='good morning'
print(s.replace('good','great'))

#split
s='red,green,blue'