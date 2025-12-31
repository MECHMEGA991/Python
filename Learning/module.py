def myfun():
    print("Hellow")

myfun()
print(__name__) # if u run this on where function is write then it print __name__  but in another file u see this file name means (module)

if __name__ == "__main__":
# if this code is directly executed by running the file its present in
    print("We are directly running this code")
    myfun()
    print(__name__)