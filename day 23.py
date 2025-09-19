print("Replit Login System")
print()

import getpass

def login():
  username = input("Username: ")
  print()
  password = getpass.getpass("Password: ")
  print()

  if username == "admin" and password == "admin":
    print("Login successful!")
    print()
    print("Welcome to Replit!")
    
  elif username == "admin" and password != "admin":
    print("Login failed!")
    print()
    print("Incorrect password!")
    print()
    login()
    print()
  elif username != "admin" and password == "admin":
    print("Login failed!")
    print()
    print("Incorrect username!")
    print()
    login()
    print()
  elif username != "admin" and password != "admin":
    print("Login failed!")
    print()
    print("Incorrect username and password!")
    print()
    login()
    print()
    
login()