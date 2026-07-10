def length(func):
    def inner_func(*args,**kwrgs):
        c=0
        for i in args[0]:
            c+=1
        print(c)
        return func(*args,**kwrgs)
    return inner_func
@length
def check_type(data):
    print(type(data))
check_type('sonu')

def isprime(func):
    def inner_func(*args,**kwrgs):
        n=args[0]
        if n%2==0 :
            print("even")
        else:
            print("odd")
        c=0
        for i in range(1,n+1):
            if n%i==0:
                c+=1
        if c==2:
            print("prime")
        else:
            print("not prime")
        return func(*args,**kwrgs)
    return inner_func
@isprime
def main(n):
    print("end")
main(11)               
            