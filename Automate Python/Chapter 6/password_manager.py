# password manager 

import pyperclip

print("Welcome to Password Manager." \
"You can store Apps and their passwords here.")


details = {}

while True:

    app_name = input("Enter the app name = ")

    if app_name in details:
        print(f"You already have a stored password for {app_name}")

    else:
        password = input("Enter the password = ")

        details[app_name] = password
        print("Your password has been stored! ")

        add_app = input("Do you want to add another app? [y/n]")

        if add_app == "y":
            continue
        else:
            break


print()
print(f"Your details = {details}")
want_pass = input("Type the app you want password for = ")
pyperclip.copy(details[want_pass])
print("Your password has been copied to your clipboard!")