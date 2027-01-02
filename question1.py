sentence = "This is a common interview question"
# Question: find the most used letters
# we can use a dictionary to count letters (each letter will be a key and each count will be a value)
counts = {} # this defines an empty dictionary

for c in sentence.lower():
    if not c.isalpha():
        continue
    if c in counts:
        counts[c]+=1
    else:
        counts[c]=1
print(counts)



# there is a better way to print it
from pprint import pprint
pprint(counts,)# this is a nicer print and puts each key on a new line instead of one line like the old one
print(sorted(counts.items(), key=lambda kv: kv[1], reverse=True)) # this sorts by value so we get the most used items from top to bottom
