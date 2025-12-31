# Conditional Expression If-else

a = int(input("Enter the age :"))

# Both if else statement work  independetly

if(a%2==0):
    print("a is even")
else:
    print("a is odd")
print("First End")


# If - elif - else ladder

if(a>=18):
    print("Adult") # Indentation gap tell u are in if section

elif(a<=0):
    print("You are entering a invalid name ")

else:
    print("Child")

print("second End of program")

# short hand if : if only one statement to be execute 
# if a>b : print(" a is greater than b")