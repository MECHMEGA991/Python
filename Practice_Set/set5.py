# 1. Write a program to create a dictionary of Hindi words with values as their English translation. Provide user with an option to look it up! 

words={
    "madad" : "Help",
    "kursi" : "chair",
    "naam"  : "name",
    "haa"   : "Yes"
}

word=input("Enter a Hindi word : ")

print(words.get(word))


# 2. write a program to input eight numbers from the user and display all the unique number once

s=set() # Empty set 
no=int(input("Enter a number ="))
s.add(no)
no1=int(input("Enter a number ="))
s.add(no1)
no2=int(input("Enter a number ="))
s.add(no2)
no3=int(input("Enter a number ="))
s.add(no3)
no4=int(input("Enter a number ="))
s.add(no4)

print(s)

# 3. Can we have a set with 18(int) and '18'(str) as a value in it

e=set()
e.add(18)
e.add("18")
print(e)

# 4. What will be the length of following set s:

s = set()
s.add(20)
s.add(20.0) # same as 20 so it will count as 20 and do not count
s.add('20')

print(s,len(s))

# 5. what is the type of 's' ? 

s={}
print(type(s))

# 6. Create an empty dictionary . Allow 4 friends to enter their favourite language as value and use as their names . Assume that the names are Unique

friends={}

name=input("Enter name :")
fav=input("Favourite language :")

friends.update({name : fav})
# friends[name]=fav

name=input("Enter name :")
fav=input("Favourite language :")
friends.update({name : fav})

# friends[name1]=fav1

# print(friends)

# 7. If the names of 2 friends are same; What will happen to the program in problem 6
# Ans : The latest value will overwrite the previous value.

print(friends)

# 8. If the language of 2 friends are same; What will happen to the program in problem 6
# Ans : Values can be same duplicates values can exit but duplicate keys does not

# 9. Can you change the values insides a list which is contaied in set S ?

s={8 , 7 , 12 , "Harry" , [1,2]}  # Invalid in python

# A set can only contain immutable (unchangeable) elements

# A list is mutable, meaning its values can be changed

# Because lists can change, Python does not allow lists inside a set

# No, you cannot change the values inside a list contained in a set, because sets do not allow mutable elements like lists.


