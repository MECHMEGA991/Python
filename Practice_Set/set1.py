# 1. Write a program to print Twinkle Twinkle Little star poem in python

# Using ''' .... ''' triple single quote . Multi lines string

print('''TWINKLE, TWINKLE, LITTLE STAR
Twinkle, twinkle, little star, how I wonder what you are. Up above the world so high,
like a diamond in the sky. Twinkle, twinkle, little star, how I wonder what you are.
When the blazing sun is set, and the grass with dew is wet. Then you show your little
light, twinkle, twinkle all the night. Twinkle, twinkle little star, how I wonder what you
are.
Then the traveler in the dark thanks you for your tiny spark. How could he see where to
go if you did not twinkle so? Twinkle, twinkle little star, how I wonder what you are.
As your bright and tiny spark lights the traveler in the dark, though I know not what you
are, twinkle, twinkle, little star. Twinkle, twinkle, little star, how I wonder what you are.''')

# Print 5 table upto 5 using repl (Read - Evaluate - Print - Loop (again start position)) it works in cmd 

# Install an external module and use it to perform an operation of your interest

import pyjokes

joke=pyjokes.get_joke()
print("\n")
print(joke)

# Write a python program to print the content of directory using the os module Search online for the funtion which does that 

import os

# Ask the user to enter a directory path
path = input("Enter the directory path you want to list: ")

try:
    # os.listdir() returns a list of names in the directory
    contents = os.listdir(path)

    print(f"\nContents of '{path}':")
    for item in contents:
        print(item)

except FileNotFoundError:
    print("Error: Directory not found!")
except NotADirectoryError:
    print("Error: That is not a directory!")
except PermissionError:
    print("Error: Permission denied!")


# label the program written in problem using comments.

