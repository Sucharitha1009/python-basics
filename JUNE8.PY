for i in range(5):
    print(i)
    break

for i in range(5):
    if i==3:
        break
    print(i)

#WAP TO ASK THE USER THE USERNAME AND PASSWORD  OF INSTAGRAM ACCOUNT BREAK THE LOOP ONLY IF BOTH USERNAME AND PASSWORD ARE CORRECT
user_name="sucharitha_10"
password="Sonu@1003"
while True:
    u_n=input("enter username:")
    pswd=input("enter password:")
    if user_name==u_n:
        if password==pswd:
            print("login Successful")
            break
        else:
            print("Invalid Password!! Try Again !!")
        
    else:
        print("user not found")
        
        
#WAP TO GUESS THE NUMBER
while True:
    num=int(input("enter a number:"))
    if num>9:
        print("number u guessed is more")
    elif num==7:
        print("number u guessed is crct!!!")
        break
    elif num>1 and num>6:
        print("number is greater than the guessed number")
    elif num<=6:
        print("number u guessed is less than the guessed number")                                                                                      

#WAP  TO PRINT ALL THE INTIAL ASCII VALUES OF A STRING TILL THE SPECIFIED CHARACkTER
s=input("enter a string:")
char=input("enter a character:")
for i in range(0,len(s)):
    if s[i]==char:
        break
    print(ord(s[i]))
        