class Book_My_Show:
    price=300
    gst=18
    platform_fee=30
    movies={'pvr':['peddi','ma inti bangaram'],'inox':['brand new day','obsession'],'single_screen':['arya','kanappa','happy']}
    def __init__(self,name,movie,timings,theatre,loc,seats):
        self.name=name
        self.movie=movie
        self.time=timings
        self.theatre=theatre
        self.loc=loc
        self.seats=seats
    def total_price(self):
        total=((self.price*self.seats)+self.platform_fee)*self.gst/100+self.price*self.seats
        return total
    def book_tickets(self):
        for i in self.movies:
            if i==self.theatre:
                if self.movie in self.movies[i]:
                    print(f'----------Welcom To Book My Show------------\nUser:{self.name}\nSeats:{self.seats}\n Show Timing:{self.time}\nMovie:{self.movie}\nTheatre:{self.theatre}\n Address:{self.loc}\n-------------------------Total price:₹{self.total_price()}')
                    break
                else:
                    print('Movie Not Found')
            
                    