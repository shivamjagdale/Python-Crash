# email = john@gmail.com

# py mcb.pyw save email 
# py mcb.pyw save username 
# py mcb.pyw list 
# py mcb.pyw email 

import sys, pyperclip, shelve

mcbshelf = shelve.open("mcb")

# Saving the clipboard text under keyword 
# Check how many command-line arguments were provided

# if the length of arguments is 3 and the 2nd argument is 
# save then :- 
if len(sys.argv) == 3 and sys.argv[1].lower() == "save":
    # save the clipboard contents
    mcbshelf[sys.argv[2]] = pyperclip.paste()

elif len(sys.argv) == 2:
    # if user wants to see all the keys with list 
    if sys.argv[1].lower() == "list":
        pyperclip.copy(str(list(mcbshelf.keys())))

    # user wants to retrive the saved content
    elif sys.argv[1] in mcbshelf:
        pyperclip.copy(mcbshelf[sys.argv[1]])

mcbshelf.close()