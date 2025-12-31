# A file is used to store data permanetaly on a computer so that it can read later or written again even after the program ends

# Files modes in python
# "r"  = read
# "w"  = write
# "a"  = append
# "r+" = read+write
# "+"  = open for updating
# "rb" = will open for read in binary mode
# "rt" = will open for read in text mode
 
# Two types of files
# 1. Text files(.txt , .c)
# 2. Binary files(.jpg , .dat)

f =open("17.file.txt") # By default in open read formate
data=f.read()
print(data)
f.close()

# Reading a file using readlines 

f=open("17.file.txt")

lines=f.readlines()
print(lines,type(lines)) # This will shows all lines in a list formate

line=f.readline() # Single line shows 
print(line,end="")

line=f.readline()
while(line!=""):
    print(line,end="")
    line=f.readline()

f.close()

lines2=f.readline()
print(lines2) # This will shows in list formate

lines3=f.readline()
print(lines3) # This will shows in list formate
f.close()

# Writing in a file

f = open("17.file.txt","w") # Before content will be delete automatically
st="This is what i write in a file"
f.write(st)
f.close()

# Append in a file

f=open("17.file.txt","a")
st="This is appending a file without deleting existing content"
f.write(st)
f.close()

# With statement 

with open("17.file.txt") as f:
    print(f.read())

# You dont have to explicitly call the close the file