# Question 1: Username Validation System

# Accept the username from the user
username = input("Enter a username: ")

# Remove spaces from the beginning and end for checking
clean_username = username.strip()

# Check the username rules one by one
if clean_username == "":
    print("Invalid username: Username must not contain only spaces.")
elif len(clean_username) < 5:
    print("Invalid username: Username must contain at least 5 characters.")
elif clean_username.lower() == "admin":
    print("Invalid username: Username must not be 'admin'.")
else:
    print("Valid username.")
