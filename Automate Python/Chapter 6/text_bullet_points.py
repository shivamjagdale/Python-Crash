text = "Sicilian Baroque is the distinctive form of Baroque architecture from the island of Sicily, off the southern coast of Italy. In addition to typical Baroque flourishes, it is distinguished by its flamboyance and use of grinning masks and putti as visual elements. The style originated during reconstruction following a 1693 earthquake. Local architects, many trained in Rome, recreated the architectural style popular in mainland Italy, prompting a trend. By the 1730s, Sicilian architects had solidified the highly decorative elements that characterise the style. From the 1780s onwards, Sicilian Baroque was gradually replaced by the newly fashionable neoclassicism. The Sicilian Baroque period reflected the social order of the island at a time when, nominally ruled by the Spanish Empire, it was in fact governed by an extravagant aristocracy which owned much of the agriculturally productive land. Sicilian Baroque gives the island an architectural character that has survived into the 21st century."

# remove unwated stuff 
remove_stuff = text.split()

# join the sentence 
sentence = " ".join(remove_stuff)

# split based on fullstop
fullstop_split = sentence.split(".")

for i in fullstop_split:
    if i:
        print("*", i.strip().rstrip()+".")