password = input("Enter a password: ")

# Boolean checks
long_enough = len(password) >= 8
has_number = ("0" in password or
              "1" in password or
              "2" in password or
              "3" in password or
              "4" in password or
              "5" in password or
              "6" in password or
              "7" in password or
              "8" in password or
              "9" in password)

# Final check
if long_enough and has_number:
    print("Password is strong.")
else:
    print("Password is weak.")