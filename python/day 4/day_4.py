#Python Strings
""" 
What is string ?
A string is a sequence of character enclosed in quotes 
"""
name = "Abhinash"
city = 'bhubaneswar'
message = """Welcome to python programming"""

print(name)
print(city)
print(message)


#String indexing

# string indexing is used to access individual characters 

name = "PYTHON"
print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])
print(name[5])

""" 
top : positive index Bottom : negative index 
remember : python indexing starts with 0 
"""





# String Slicing 
""" 
Syntax: [start:stop:step]"""

name = "PYTHON"
print(name[0:3])
print(name[0:3:1])
print(name[2:3])
print(name[1:3:5])
print(name[::-1])

# the stop index is excluded


#string methods  

first = "hello"
second = "world"

print(first + " " + second) 
print(first * 3)
print("h" in first)
print("z" not in first)
print(first.upper())
print(first.lower())
print(first.capitalize())
print(first.title())
print(first.strip())
print(first.replace("h", "H"))
print(first.split("m"))
print(first.find("L"))



"""   
IMPORTANT STRING METHODS


this methods are used frequently in real python programming

upper() : convert string to uppercase
lower() : convert string to lowercase
title() : capitalize each word
capitalize() : capitalize first letter of string
strip() : 	Removes surrounding whitespace
replace() : replace text
split() : split string into list 
JOIN(): Joins strings 
find() : find position of text
count() : count occurrences 
startswith() : check if string starts with specified substring
endswith() : check if string ends with specified substring

"""
#EX 
text = " python world "

print(text.upper())
print(text.lower())
print(text.title())
print(text.strip())
print(text.replace("python", "hello"))


# different example


name = "Abhinash Bishoi"
print(name.split())
print(name.count("i"))
print(name.find("Bishoi"))
print(name.startswith("Abhi"))
print(name.endswith("Bishoi"))


#Strings are immutable

# immutable means we can not directly change an existing string character 

#here is an incorrect ex
"""  
name = "python" 
name[0] = "j"  # this will give error because string is immutable"""

#this is the correct way to change a string character 

name = "python"
name = "j" + name[1:]
print(name) #this is the correct way

#String formatting 
# learn  f-strings properly 

name = "Abhinash"
age = 22
course = "python"

print(f"my name is {name}. i am {age} year old.i am learning{course} programming language ")


#you can also format decimal numbers:
price = 99.9845
print(f"Price: {price:.2f}") 

