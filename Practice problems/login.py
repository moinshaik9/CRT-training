#take a username
username = input("enter username: ")

#first condition: check if username is correct
if username == "admin":
    password = input("enter password: ")
    #nested condition: check if password is correct
    if password == "1234":
        print("login successful")
    else:
        print("incorrect password")
else:
    print("incorrect username")
    
    #nested condition definition: a conditional statement inside another conditional statement is called a nested condition