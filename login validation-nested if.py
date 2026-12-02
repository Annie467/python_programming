
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin":
    if password == "12345":
        print("Login successful! Welcome.")
    else:
        print("Incorrect password.")
else:
    print("Invalid username.")
                            
