#Marco was here
#code run without errors
#Line 21 was changed for simplicity


def login (username_input, password_input):
    if username_input == username and password_input == password:
        return True
    else:
        return False
    

username = "student"
password = "python123"

username_input = input("please enter your username: ")
password_input = input("please enter your password: ")

print("welcome")

if login(username_input, password_input): #changed for simplicty
    print("welcome you are in")
else:
    print("INCORRECT")
