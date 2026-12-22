f = open("C:\\Users\\Shivam\\Desktop\\stuff.txt", "r")

a = f.read()

splitting = a.split(" ")

for index,word in enumerate(splitting):
    if word == "ADJECTIVE":
           new_word = input("Enter a word for ADJECTIVE = ")
           splitting[index] = new_word

    if word == "NOUN":
           new_word = input("Enter a word for NOUN = ")
           splitting[index] = new_word

    if word == "ADVERB":
           new_word = input("Enter a word for ADVERB = ")
           splitting[index] = new_word  

    if word == "VERB.":
          new_word = input("Enter a word for VERB = ") 
          splitting[index] = new_word

print(" ".join(splitting))           