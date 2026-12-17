'''  
tuple  

a tuple is an ordered immutable collection of elements in python 

'''

#lets create an tuple

student = ("Abhinash", 22 , "CSE")
print(student)

#() parentheses used to define tuple

"""  
Characteristics of tuple 

 ordered 
the elements stays in the same ordered in which we added them

"""

number = (10,20,30)
print(number)


"""   
 immutable 
after creating a tuple we cannot directly update the existing values

"""


""" number = (10,20,30)
number[0]=100    this will show typeerror
print(number)

"""

"""  
 allow duplicate 

we can store same value multiple times in tuple
"""

number = (10, 20, 10, 30)
print(number)


"""  
  Allow different datatype
we can store different data types like string , integer , float and boolean 
"""

data = ("abhinash", 22, 85.4, True)
print(data)



"""Difference between List and Tuple
Feature	              List	        Tuple
Syntax	               []	         ()
Ordered	               Yes	         Yes
Mutable	               Yes	         No
Duplicates	           Yes	         Yes
Different data types   Yes	         Yes        


remember :
list = Mutable
Tuple = immutable



"""



# Assessing Tuple Element 
# Tuples are indexing just like lists.


fruits = ("Apple", "Banana", "Mango", "orange")

print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits[-1])






"""   
Tuple Slicing
it extracts selected elements from a tuple is called tuple slicing
"""

number = (10,20,30,40,50)

print(number[1:4])
print(number[:3])
print(number[::-1])
print(number[0:])



"""  
start = Starting the index
stop = stop the index
step = how many position to skip 
"""



"""  
tuple method 

A. count() how many times a value appears

"""

number = (10, 20, 10, 30, 10)
print(number.count(10))



"""  
B. index()  return the index of first occurrence

"""
number = (10, 20, 10, 30, 10)
print(number.index(30))

""" 
single element tuple  
  it is the tuple which contain only one tuple for that we need a comma , for example a = ("abhi",)
 
"""

my_tuple = (120,)
print(my_tuple)
print(type(my_tuple))


"""  
tuple packing and unpacking 

packing : putting multiple value into one tuple 
"""

student = "rahul", 12, "CSE"
print(student)


"""   
unpacking : Assigning tuple values to separate variable 
"""

student = ("rahul", 21 , "CSE")
name,age,course = student
print(name)
print(age)
print(course)




#python set

"""   
set : A Set is a collection in Python that stores unique values. It does not allow duplicate elements. If we add the same value multiple times, Python automatically keeps only one occurrence of that value.


"""


number =  {10, 20, 30, 20, 10}
print(number)

# duplicate value automatically removed 

# we use {} to make an set for empty set we use ()

"""   
- Unordered – No fixed positional order.
- Mutable – You can add or remove elements.
- Unique – No duplicates.
- No indexing – You cannot access elements using [0].
- Different hashable data types can be stored together.

"""


"""  
Example: No indexing
fruits = {"Apple", "Banana", "Mango"}
print(fruits[0])

output : TypeError0
"""

"""  
create an empty set
{} create an empty dictionary 
set() create an empty set

"""


a = {}
b = set()
print(type(a))
print(type(b))



"""   
Adding Element

use add() to add an element
"""

fruits = { "apple ", " banana "}
fruits.add("mango")
print(fruits)


# use ()update to add multiple element

fruits = {"Apple", "Banana"}
fruits.update(["mango","orange"])
print(fruits)



"""  
Removing Elements from a Set
1. remove(x) – Removes a specific element. Gives an error (KeyError) if the element doesn't exist.

2. discard(x) – Removes a specific element. Doesn't give an error if the element doesn't exist.

3. pop() – Removes and returns an arbitrary element from the set.

4. clear() – Removes all elements from the set.
"""
""" 
Easy way to remember:
- remove() = Remove with error.
- discard() = Remove without error.
- pop() = Remove any one element.
- clear() = Remove everything.
"""

#ex 

number = {10,20,30}
number.discard(30)
print(number)



""" 
set operations 

set operations are used to combine or compare two or more sets



1. union (|)
combines all unique elements from both sets.
"""

a = {1,2,3}
b = {3,4,5}

print( a|b)


"""  
2. intersections (&)

returns only the common elements between two sets

"""
a = {1,2,3}
b = {3,4,5}

print( a&b)

"""  
3. difference (-)

return elements present in first set but but not in the second set 
"""
a = {1,2,3}
b = {3,4,5}

print( a - b)

"""  
4. symmetric difference (^)

return elements that are present in either set but not in both

"""
a = {1,2,3}
b = {3,4,5}

print( a ^ b)

# in this the common are removed 


""" 
Subset(<=)

if the value of A is present in set B then A is the subset of B
"""
A = {10, 20}
B = {10, 20, 30, 40}
print(A <= B)
 
""" 
superset(>=)
if in B all the element in A are present then B is the subset of A
"""

a = { 10 , 20}
b = {10,20,30,40}
print(b >= a)


"""  
Disjoint sets (isdisjoint())
checks whether two set have no common elements
"""

a = {10,20}
b = {30,40}
print(a.isdisjoint(b))


""" 
what is dictionary?
it is a collection of data where we stores data in key and value formate


Important Points
1. Dictionary stores data in key-value pairs.
2. Dictionary is written using curly brackets {}.
3. Keys must be unique.
4. Values can be duplicated.
5. Dictionary is mutable (we can change its data).


Key = Label and Value = Actual Data
"""


Student = { 
           
    "name": "Abhinash",
    "age": 22,
    "branch": "CSE"
           
           }

print(Student)

""" 
- Key = Used to identify data.
- Value = Actual data stored.
- : = Separates key and value.
- , = Separates different pairs.

"""

"""  
Characteristics of Dictionaries
1. Ordered: Maintains insertion order in modern Python.
2. Mutable: You can add, update and delete entries.
3. Unique keys: Duplicate keys are not stored separately.
4. Values can repeat: Multiple keys can have the same value.
5. Different data types: Keys and values can use different data types, but keys must be hashable.

"""


student = {
    "name": "rashul",
    "age": 22,
    "age": 32,
    "branch": "CSE"
  
}


print(student)

# why 32 because python encounters "age" twice the second replace the first value



"""  
Assessing Dictionary values

we can access dictionary value using their keys.
"""
student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE"
}

print(student["name"])
print(student["age"])


"""  
using get() method 
we use this when we need to access the value of a specific key in dictionary 

"""

student = {"name": "Rahul", "age": 21}
print(student.get("name"))
print(student.get("city"))
print(student.get("city", "Not found"))


"""  
adding and updating elements 

we use assignment to add new key value pairs or update existing ones
"""

student = {
    
    "name": "rahul",
    "age" : "22"
    
}

student["city"] = "bhubaneswar"
student["age"] = 21

print(student)




""" 
 Removing Dictionary Elements
Python provides several ways to remove elements.
Method	Meaning
pop(key)	 Removes a key and returns its value
popitem()	 Removes the last inserted pair
del	         Deletes a specified key
clear()	     Removes all entries

"""

#ex of pop()

student = {
    "name": "Rahul",
    "age": 21,
    "city": "Delhi"
}
remove_value = student.pop("age")
print(remove_value)
print(student)


#ex of del

student = {"name": "Rahul", "age": 21}
del student["age"]
print(student)

#ex of clear 

student = {"name": "Rahul", "age": 21}
student.clear()
print(student)


# keys() , values() and items()

student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE"
}
print(student.keys())
print(student.values())
print(student.items())

""" 
- keys() → Saari keys deta hai.
- values() → Saari values deta hai.
- items() → Key aur value dono deta hai.
"""


#loop through keys

student = {
    "name" : "abhinash",
    "age" : 22,
    "branch": "cse" 
}


for key in student.keys(): #we can write like this also for key in student:
    print(key)
    
    
#loop through values
student = {
    "name" : "abhinash",
    "age" : 22,
    "branch": "cse" 
}
for value in student.values():
    print(value)
    
    
#loops through keys and values 

student = {
    "name" : "rahul",
    "age" : 22,
    "branch": "cse" 
}
for key , value in student.items():
    print(key, value)
    
    

""" 
Nested Dictionaries 

when we store a dictionary inside another dictionary is call nested dictionaries

"""

#ex 

student = {
    "student1": {
        "name": "rahul",
        "age": 22,
        "branche": "CSE"
    },
    
    "student2":{
         "name": "abhi",
                "age": 32,
                "branche": "it"
    }
}
print(student)
#lets see how can we access nested dictionary values > suppose we want "rahul" name okh for that we have to write this
print(student["student1"]["name"])
#now student 2 we want age for that we have to write this 
print(student["student2"]["age"])
#now lets see how can we update nested dictionary values
student["student1"]["age"] = 12
print(student["student1"]["age"])
#now learn how to add new keys
student["student1"]["city"] = "bhubaneswar"
print(student["student1"])
    





#Advanced Dictionary Methods

""" 
1. update()
2. popitem()
3. setdefault()
"""


"""  
update() method


the update method 

if the key is already exist the it value get update or if the key is not present the an new key value pair get added

"""



student = {
    
    
    "name": "rahul",
    "age": 22
}
student.update({"age": 23, "city": "bbsr"})
print(student)



"""  
popitem()

in dictionary the last key value is inserted popitems() remove that 
"""

student = {
    "name": "Rahul",
    "age": 21,
    "city": "Delhi"
}
student.popitem()
print(student)


#setdefault() method
"""  
If the key already exists in the dictionary, the setdefault() method returns its existing value. If the key does not exist, it adds the key with the specified default value and returns that value
"""

student = {
    "name": "Rahul",
    "age": 21
}
student.setdefault("city", "Bhubaneswar")
print(student)
student.setdefault("age", 25)
print(student["age"])

"""  
Method	        Purpose
update()	    Add or update key-value pairs
popitem()	    Remove last inserted pair
setdefault()	Get a value or insert a missing key

"""