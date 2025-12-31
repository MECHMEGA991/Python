# Dictionaries - List key value pairs 

marks={
    "Harry" :55,
    "Rahul" :88,
    "Ramesh":65,
    "list"  :[1,2,6]
}
# print(marks ,type(marks))
# print(marks["Harry"])

# print(marks["list"])

# Properties 

# It is undordered
# It is mutable
# It is indexed
# Cannot contain duplicate keys

# Methods
marks={
    "Harry" :55,
    "Rahul" :88,
    "Ramesh":65,
    "list"  :[1,2,6]
} 

print(marks.items())
print(marks.keys())
print(marks.values())

marks.update({"Harry":98})
print(marks.items())


print(marks.get("Harrys"))  # it give none  (better)
print(marks["Harry"])       # it gives of Error

print(len(marks))
 

