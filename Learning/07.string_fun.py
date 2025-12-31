name="harry ram"

print(len(name))                 # Gives the length of the string [Including spaces ]
print(name.endswith("y"))        # It returns whether last word match or not
print(name.startswith("Ha"))     # It returns whether starting word match or not
print(name.capitalize())         # Only capatalize first word not every word
print(name.find("m"))            # Find the word location at first appearance in the string
print(name.title())              # Capetalize first word of each letter in a string
print(name.count("a"))           # Count the total no. of appearance in the string

line = "Harry is a very very good boy"
print(line.replace("very" , "bad")) # It will replace all the occurnece of word in a string
print(line.upper())                 # Uppercase all the string
print(line.lower())                 # lowercase all the string

line = "    Harry is a very very good boy   "
print(line.strip())                 # Remove all the leading and tailing spaces 

# Escape Sequence Character

# \n - New line , \t - tab space

line = "Harry 'is' a \"very very\" good boy"
print(line)
