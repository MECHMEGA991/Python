# 1. Write a program to open three files 1.txt, 2.txt and 3.txt if any these files are not present, a message without exiting the program must be printed prompting the same

# try :
#     with(
#     open("file1.txt","r") as f,
#     open("file2.txt","r") as g,
#     open("file3.txt","r") as h
#     ):
#         f.read()
#         g.read()
#         h.read()
# except Exception as e:
#     print(e)

# 2.Write a program to print third, fifth and seventh element from a list using enumerate function.

# list=[1,2,3,4,5,6,7,8,9,10]

# for index , i in enumerate(list):
#         if(index is 3 or index is 5 or index is 7):
#             print(f"Index {index} = {i}")

# 3. Write a list comprehension to print a list which contains the multiplication table of a user entered number.

# n=int(input("Enter a table ="))

# list=[i*n for i in range(1,11)]

# print(list)

# 4. Write a program to display a/b where a and b are integers. If b=0, display infinite by handling the ‘ZeroDivisionError’.

# try:
#     a=int(input("Enter a Number = "))
#     b=int(input("Enter b Number = "))

#     print(a/b)
# except ZeroDivisionError as e:
#     print("Infinte")
    
# 5. Store the multiplication tables generated in problem 3 in a file named Tables.txt.

n=int(input("Enter a table ="))

list=[i*n for i in range(1,11)]

with open("set12.txt","a") as f:
    f.write(f"Table of {n} : {str(list)} \n")
    
