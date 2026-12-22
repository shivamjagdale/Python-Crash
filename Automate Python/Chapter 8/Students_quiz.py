"""Saving something"""
# py mcb.py save email 
# sys.argv = mcb.py save email
#               0     1    2

"""Retriving something from saved (list) or a particular thing"""
# py mcb.py list/email
# sys.argv = mcb.py list/email
#               0      1


"""Deleting"""
# Deleting a particular key 

# py mcb.py delete /email
# sys.argv = mcb.py delete /email
#               0     1       2


# Deleting the entire list 
# py mcb.pyw DELETE
# sys.argv = mcb.pyw DELETE
#               0      1

import sys, pyperclip, shelve     
                                                             
mcbshelf = shelve.open("workingg")

# saving the clipboard text under the keyword

if len(sys.argv) == 3 and sys.argv[1].lower() == "save":
    mcbshelf[sys.argv[2]] = pyperclip.paste()

# retriving the texts from stored stuff 
elif len(sys.argv) == 2:

    # see if the user wants to retrive list 
    if sys.argv[1].lower() == "list":
        pyperclip.copy(str(list(mcbshelf.keys())))

    # else see if the user wants to retirve a particular item
    elif sys.argv[1] in mcbshelf:
        pyperclip.copy(mcbshelf[sys.argv[1]])

    # delete an entire list 
    elif sys.argv[1] == "DELETE":
        mcbshelf.clear()

# Deleting a particular key 
if len(sys.argv) == 3 and sys.argv[1] == "delete":
    del mcbshelf[sys.argv[2]]