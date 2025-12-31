# Recursion : It is a technique in which function call itself again again to solve problem by breaking into smaller parts

# Factorial

def fact(n):
    if(n==0 or n==1):
        return 1

    return n*fact(n-1)

n=int(input("Enter a number = "))

print(fact(n))