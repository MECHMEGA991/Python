import random
import os

# write a program to read the text from a given file 'poem.txt' and find out whether it contains the word "twinkle"

f=open("set9.txt")
word=f.read()
if("twinkle".lower() in word.lower()):
    print(f"Yes twinkle is present")
else:
    print("Not present")

f.close()

# The game function let a user to play a game and returns the score as an integer. You need to read a file 'Hi.score.txt'
# which is either blank or contain the previous HISCORE . You need write a program to update the Hi-score whenever the break function Break its

f=open("setscore91.txt","+")
# Lets make a guessing game

def game():
    print("You are playing game")
    score=random.randint(1,100)

    # Fetch this score
    with open("Setscore91.txt","r") as f:
        hiscore=f.read()
        if(hiscore!=""):
            hiscore=int(hiscore)
        else:
            hiscore=0

    print("Your score is ",score)
    if(score>hiscore):
        # write this hiscore in the file
        with open("setscore91.txt","w") as f:
            f.write(str(score))
        
    return score
game()

# 3. write a program to generate multiplication table from 2 to 20 and write it into different files
# place this file in a folder for 13 yead old 

def generatetable(n):
    table=""
    for i in range(1,11):
        table+=f"{n} X {i} = {n*i}\n"

    with open(f"tables/table_{n}.txt","w") as f:
        f.write(table)
    

for i in range(2,21):
    generatetable(i)


# 4. A file contain with word Donkey multiple times in a file replace it with ######

word= "Donkey"
with open("set9donkey.txt","r") as f:
    content=f.read()
   
    contentnew=content.replace(word,"######")

with open("set9donkey.txt","w") as d:
    d.write(contentnew)

        



# 5. write a program to mine a log file and find out whether it contains 'python'

word="Python"

with open("log.txt") as f:
    content=f.read()


if(word.lower() in content.lower()):
    print("Yes python is present")
else:
    print("Not present")



# 6. write a program to find out the line number where python is present from que 5

word="python"
with open("log.txt") as f:
    lines=f.readlines()

lineno=1
for line in lines:
    if(word in line):
        print(f"Yes python is present at {lineno}")
    lineno+=1

else:
    print("Not present")

# 7. write a program to make a copy of a text file "this.txt" 

with open("set9.txt") as f:
    content=f.read()

with open("this1.txt","w") as f:
    f.write(content)

# 8. write a program to find out whether a file is identical & mathes all the content of another file

with open("set9.txt") as src:
    src=f.read()

with open("this1.txt") as dest:
    dest=f.read()

if(src==dest):
    print("Its Identical")
else:
    print("Not identical")

# 9. Write a program to wipe out all the contents of a file using python

with open("this1.txt","w") as f:
    pass

# 10. Write a program to rename a file to "rename_by_python.txt"
   
os.rename("this.txt","this1.txt")

# 11. Repeat program 4 for a list of such words for be censored

words=["Donkey","is","very"]

with open("set9donkey.txt","r") as f:
    content=f.read()

    
for w in words:
    content=content.replace(w,"#"*len(w))

with open("set9donkey.txt","w") as d:
    d.write(content)

