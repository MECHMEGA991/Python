# 1. Write a python program to display a user entered name followed by Good afternoon using input() function

name=input("Enter Your name : ")

print(f"Good Afternoon {name}")

# # 2. write a program to fill in a letter template given in below with name and date

letter='''Dear <|Name|>
You are Selected !
<|Date|>'''

print(letter.replace("<|Name|>",name).replace("<|Date|>","24 sept.2025")) # You can do chaining in a string to replace 

# 3. Write a string to detect double space in a string

a="Rahul is a good  boy"  # Find the double space index in a string if not present return -1
print(a.find("  ")) 

# 4. Replace the double space from problem 3 with a single spaces

print(a.replace("  "," "))

# 5. Write a program to format the following letter using escape sequence character

line = "Dear Harry,\n\tthis python course is nice.\n\tThanks!"
print(line)
