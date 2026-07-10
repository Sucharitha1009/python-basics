class Employee:
    cmp_name='Google'
    pf=2500
    tax=18
    def __init__(self,name,empid,ctc,role,mail,phn):
        in_hand_sal=(ctc-((ctc/100)*self.tax))/12-self.pf
        print(f'------------Employee Details------------\n Company Name:{self.cmp_name} \n Name:{name}\n Employee Id:{empid}\n Designation{role} \n Email Id:{mail}\n Contact:{phn}\n Cost To Company:{ctc}\n In Hand Salry:{in_hand_sal}')
obj=Employee('Sucharitha',1234,600000,'Python Developer','sucharitha10@gmail.com',9988776655)

#constructor without parameter
class Sample:
    def __init__(self):
        a=10
        b=20
        print(a,b)
obj=Sample()

#accesing object variable in instance method
class Book_My_Show:
    price=300
    gst=18
    platform_fee=30
    def __init__(self,name,movie,timings,theatre,loc,seats):
        ...
    def book_tickets(self):
        print(name,movie)
obj=Book_My_Show('xyz','abc','10pm','sandhya','rtc cross road',5)
# obj.book_tickets() NameError: name 'name' is not defined