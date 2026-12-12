#Objective: Build a Python program that evaluates password strength.

#Your program should eventually:
#- Accept a password.
#- Check its length.
#- Check for uppercase letters.
#- Check for lowercase letters.
#- Check for numbers.
#- Check for special characters.
#- Classify its strength.
#- Explain weaknesses in the password.
#You'll encounter:
#- Strings.
#- Functions.
#- Loops.
#- Boolean conditions.
#- String methods.
import getpass
password = getpass.getpass("Enter your password:")
max_attempts =5
attempts =0 

special_characters = "?!@#$%^&*_+|:?><,./;\ "
attempts +=1
while attempts < max_attempts:
 while True:
    if len(password) < 8:
        print(f"Your password should have at least 8 characters")
    if not any(char.isupper() for char in password):
        print(f"Your password should have at least an uppercase letter")
    if not any(char.islower() for char in password):
        print(f"Your password should have at least a lowercase letter")
    if not any(char.isdigit() for char in password):
        print(f"Your password should have at least a digit innit")
    if not any( char in special_characters for char in password):
        print(f"Your password lacks a special character")
    is_strong = (
        len(password) >= 8
    and any(char.isupper() for char in password ) 
    and any(char.islower() for char in password ) 
    and any(char.isdigit() for char in password ) 
    and any(char in special_characters for char in password )
    )
    if is_strong :
        print(f"Your password is strong")
        break
    else:
        print(f"Try again...")