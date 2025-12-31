# There are many built-in exceptions which are raised in python when something goes wrong.
# Exception in python can be handled using a try statement. The code that handles the
# exception is written in the except clause.

try:
    a=int(input("Hey, Enter a number: "))
    print(a)

except Exception as e:
    print(e)

print("Thank You")

# try:
#  Code
# except ZeroDivisionError:
#  Code
# except TypeError:
#  Code
# except:
# Code # All other exceptions are handled here.

# RAISING EXCEPTIONS
# We can raise custom exceptions using the ‘raise’ keyword in python.

a=int(input("Hey, Enter a number: "))
b=int(input("Hey, Enter a number: "))

if(b==0):
    raise ZeroDivisionError("Hey our program is not meant to divide no. by zero")
else:
    print("Division of a and b is ",a/b)

# Try with else
try:
    a=int(input("Hey, Enter a number: "))
    print(a)

except Exception as e:
    print(e)

else:
    print("I am inside the else")

# Try with finally
# finally will run in any ways for better understand
# if u make a function and return the value then below that could not run but finally will run this is use of finally 

def main():
    try:
        a=int(input("Hey, Enter a number: "))
        print(a)
        return

    except Exception as e:
        print(e)
        return

    finally:
        print("I am inside the finally")

main()

