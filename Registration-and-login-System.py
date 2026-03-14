# ----------Login / registration system-------------

import json
import os

# create student.json file
registration_data = "student.json"

def load_users():
    if not os.path.exists(registration_data):
        return {}
    with open(registration_data, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {}

def save_users(users):
    with open(registration_data, "w") as file:
        json.dump(users, file, indent=4)

# username input, validation, and check if already register
def username(users):
    while True:
        user = input("Enter a username: ")
        if len(user) < 7:
            print("Username must be at least 7 characters long.")
        elif not any(char.isdigit() for char in user):
            print("Username must contain at least one digit.")
        elif user in users:
            print("Username already registered. Please choose a different username.")
        else:
            return user

# password input, validation,
def password():
    while True:
        pwd = input("Enter a password: ")
        if len(pwd) < 8:
            print("Password must be at least 8 characters long.")
        elif not any(char.isdigit() for char in pwd):
            print("Password must contain at least one digit.")
        elif not any(char in "#@!$%&*" for char in pwd):
            print("Password must contain at aleast one special character like #@!$%&*")    
        elif not any(char.isupper() for char in pwd):
            print("Password must contain at least one uppercase letter.")
        else:
            return pwd
        
# confirm password input, validation.
def confirm_password(pwd):
    while True:
        confirm = input("Confirm password: ")
        if confirm != pwd:
            print("Passwords do not match. Please try again.")
        else:
            return confirm

# email input, validation, and check if already register
def email(users):
    while True:
        mail = input("Enter your email address: ")
        if mail in [u.get("email") for u in users.values()]:
            print("Email already registered. Please use a different email address.")
        elif "@" not in mail or "." not in mail:
            print("Invalid email address. Please enter a valid email.")
        elif not mail.endswith("@gmail.com"):
            print("Email must be from the gmail.com domain.")
        elif not mail.endswith("@gmail.com"):
            print("Email must be from the gmail.com domain.")
        elif mail.count("@") != 1 or mail.startswith("@") or mail.endswith("@"):
            print("Invalid email format.")
        elif mail.startswith("."):
            print("Invalid email format. Email cannot start with a dot or contain uppercase letters.")
        else:
            return mail
          
        
#call all function
def registration():
    print("\n-------Welcome to Registration system------\n")
    users = load_users()
    user = username(users)
    pwd = password()
    confirm = confirm_password(pwd)
    mail = email(users)
    security_question =  input("Enter your favorite color: ").lower()

    if pwd != confirm: 
        print("Passwords do not match.")
        return

    users[user] = {
        "Password": pwd,
        "Email": mail,
        "Favorite Color": security_question
    }

    save_users(users)
    print("\n----------Registration successful! Thank you for registration.----------\n")   

# ------------- login system ---------------

def user_login():
    while True:
        print("\n-------Welcome to login system------\n")
        users = load_users()
        username_login = input("Enter your username: ")
        password_login = input("Enter your password: ")
        secturity_question_login = input("Enter your favorite color: ")

        if username_login not in users:
            print("User is not registered. please registration before login")
            break
        elif users[username_login].get("Password") != password_login:
            print("Incorrect password.")
        
        elif users[username_login].get("Favorite Color") != secturity_question_login:
            print("Your security answer is wrong")
            
        else:    
            print("\n--------Login successful.-------\n")
            break
         
    
#main fuction where get user input and respond
def main():
    print("\n--- Welcome to the Login and registration system! ---")
    while True:
        print("1. login \n2. Registration \n3. Exist ")
        choose = input("Enter your choose: ")
        
        if  choose == "1":
            user_login()

        elif choose == "2":
            registration()

        elif choose == "3":
            print("\n--------Thanks for using our system----------\n")
            break 
        else:
            print("invalid choose")   
    

# call main fuction
if __name__ == "__main__":
    main()