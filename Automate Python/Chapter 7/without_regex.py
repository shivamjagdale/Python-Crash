message = 'Call me at 415-555-1011 tomorrow. 415-555-9999 is my office.'
#print(len(a))

def isPhoneNumber(text):

    # see if text contains exactly 12 characters (phone no)
    if len(text) != 12:
        return False

    # check 1st 3 characters 
    for i in range(0,3):
        if not text[i].isdecimal():
            return False 
    
    # check hyphen
    if text[3] != "-":
        return False

    # Check next 3 digits 
    for i in range(4,7):
        if not text[i].isdecimal():
            return False 

    # check 2nd hypen 
    if text[7] != "-":
        return False 

    # check the final 4 digits 
    for i in range(8,12):
        if not text[i].isdecimal():
            return False 
    return True 

print(isPhoneNumber('415-555-4242'))
print(isPhoneNumber("Hello"))


# This is when searching for a number in string 
for i in range(len(message)):
    chunk = message[i:i+12]

    if isPhoneNumber(chunk):
        print(f"Number found = {chunk}")
print("Done")