# For loop is used to iterate through sequence like list, tuple, or string[iterative]

#Use a for loop when:

# You know in advance how many times the loop should run
# You are looping over a sequence (list, tuple, string, range, etc.)

# ## List
l= [54,7,"Rohan","Rahul"]

for i in l:
    print(i)

# ## Tuple
t=(54,"komal",56.9)

for i in t:
    print(i)

# ## String
s="Harry"

for i in s:
    print(i)

## Range based for Loop

li=(1,8,9,6,7)

for i in range(2,4): # include start , exclude stop
    print(li[i])

### FOR LOOP WITH ELSE ###

l= [54,7,"Rohan","Rahul"]

for i in l:
    print(i)
else:
    print("Done")

### Break statement

for i in range(10):
    if(i==5):
        break  # Exit the loop 
    print(i)

### Continue statement

for i in range(10):
    if(i==5):
        continue  # skip this iteration
    print(i)

### pass statement
for i in range(10):
    pass  # It instruct to do nothing , it does'nt give any error while we can do another work

    

