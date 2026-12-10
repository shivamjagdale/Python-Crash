import re 

# create the pattern we want to look for 
phone_number_pattern = re.compile(r"\d{3}-\d{3}-\d{4}")

# search 
mo = phone_number_pattern.search("My number is = 235-159-9812.")

# print the number 
print(f"Number found = {mo.group()}")