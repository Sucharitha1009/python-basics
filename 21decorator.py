# def count(func):
#     count=0
#     def inner_func(*args,**kwrgs):
#         nonlocal count
#         count+=1
#         # inner_func.c+=1
#         func(*args,**kwrgs)
#         # print(f'function called for {inner_func.c} times')
#         print(f'function called for {count} times')
#     # inner_func.c=0
#     return inner_func
# @count
# def add(a,b):
#     print(a+b)
# add(10,20)
# add(10,10)

# def check_pos(func):
#     def inner_func(*args,**kwrgs):
#         for i in args:
#             if type(i)in (int,float) and i<0:
#                 print("some numeric args are negative")
#                 return
#         print("all numeric args are positive")
#         func(*args,**kwrgs)
#     return inner_func
# @check_pos
# def multi(a,b):
#     print(a*b)
# multi(2,3)
# multi(-1,-2)

def up_str(func):
    def inner_func(*args,**kwrgs):
        res=func(*args,**kwrgs)
        return res.upper()
    return inner_func
@up_str
def main(s):
    return s
print(main("sucharitha"))
    
@up_str
def greet():
    return 'hello world'
print(greet()) 