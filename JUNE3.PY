'''TO VALIDATE THE PASSWORD WHERE FOR  PASSWORD MUST CONTAIN ATLEAST ONE UPPER CASE CHARACTER AND ONE LOWERCASE 
CHARACTER AND A DIGIT AND ATLEAST A SPECIAL CHARACTER AND PASSWORD SHOULD NOT CONTAIN SPACES IN IT PRINT THE
APPROPRIATELY AND PASSWORD LENGTH MUST BE MORE THAN 8 CHARACTERS LESS THAN 15 CHARACTERS'''

uc=0
lc=0
digit=0
sp=0
space=0
pswd=input("enter the password:")
i=0
while i<len(pswd):
    char=pswd[i]
    if "A" <= char <="Z":
        uc+=1
    elif "a" <= char <="z":
        lc+=1
    elif "0" <= char <= "9":
        digit+=1
    elif ""==char:
        space+=1
    else:
        sp+=1
    i+=1
if len(pswd)>=8:
    if len(pswd)<=15:
        if uc>=1:
            if lc>=1: 
                if digit >=1:
                    if sp>=1:
                        if space==0:
                            print("password is valid")
                        else:
                            print("password should not contain spaces")
                    else:
                        print("password must contain atleast one special character")
                else:
                    print("password must contain atleast one number")
            else:
                print("password must contain atleast one lowercase  letter")
        else:
            print("password must contain atleat one uppercase letter")
    else:
        print("password exceeds 15 characters")
else:
    print("passwowrd is too short")