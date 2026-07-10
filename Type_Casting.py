#converting multi vdt
# String to all dt
s='sucharitha'
# print(int(s))#ValueError: invalid literal for int() with base 10: 'sucharitha'
# print(float(s)) #ValueError: could not convert string to float: 'sucharitha
# print(complex(s)) ValueError: complex() arg is a malformed string
print(bool(s)) #True
print(list(s)) #['s', 'u', 'c', 'h', 'a', 'r', 'i', 't', 'h', 'a']
print(tuple(s)) #('s', 'u', 'c', 'h', 'a', 'r', 'i', 't', 'h', 'a')
# print(dict(s)) ValueError: dictionary update sequence element #0 has length 1; 2 is required
print(set(s)) #{'t', 'h', 'i', 'a', 'u', 's', 'r', 'c'}

#list to all dt
l=[10,'sonu',20.5,True,3+5j]
# print(int(l)) #TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
#print(float(l)) #TypeError: float() argument must be a string or a real number, not 'list'
# print(complex(l)) #TypeError: complex() first argument must be a string or a number, not 'list'
# print(bool(l))#True
print(str(l))#[10, 'sonu', 20.5, True, (3+5j)]
print(tuple(l)) #(10, 'sonu', 20.5, True, (3+5j))
print(set(l)) #{True, 10, (3+5j), 20.5, 'sonu'}
print(dict(l)) #TypeError: cannot convert dictionary update sequence element #0 to a sequence

                                                          
