def login (username_input, password_input):
    if username_input == username and password_input == password:
        return True 
    else:
        return False
    

username = "student"
password = "python123"

print("welcome")

username_input = input("please enter your username: ")
password_input = input("please enter your password: ")

if login(username_input, password_input) == True:
    print("welcome you are in")
else:
    print("INCORRECT")
