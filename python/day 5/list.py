#What is a list 
# a list is an ordered , mutable collections that can store multiple elements of different data types

number = [20,30,40]
number.append(50)
print(number)

""" 
list indexing 
every list have an position that position number is called index 

python index start from 0 not 1


"""

#Example

fruits = ["apple", "banana" , "cherry", "mango"]
print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits[3])


""" 
Negative indexing 

in negative indexing we start from the last element of the list its start from -1 not 0
"""


fruits = ["apple", "banana"," cherry"]
print(fruits[-1])
print(fruits[-2])
print(fruits[-3])



""" 
list slicing

it means process of accessing a certain part (middle or any where of the list) of the list with out changing the original list



"""

#example 

number = [ 10,20,30,40,50,60]
print(number[1:4])



 
#Different slicing methods

number = [10,20,30,40,50,60]

print(number[:3])#get elements from the start to index 3(3 is not included)
print(number[2:])#get elements from index  2 to end 
print(number[:])#it create a copy of the list
print(number[::2])#get every second elements from list like one then next skip then next element then skip and so on 
print(number[::-1])# it give the list in reverse order



""" Adding elements to  a list
python provide 3 important methods 
append()
insert()
extend()

1 append() add item to the end of the list
"""

#ex
fruits = ["apple","banana" , "cherry "]
fruits.append("mango")
print(fruits)


# with multiple values

numbers = [2,3,4,5,6]
numbers.append([7,8,9,10])
print(numbers)


"""
insert()
by using this we can add an item to a specific position in the list we want 

"""

#ex
languages = ["Python", "Java", "JavaScript"]
languages.insert(1,"c++")
print(languages)



""" 
extend()
it add one whole list to the different list end mean ek list ko le kr dusre list ke end me add pr deta h
"""

#ex

languages = ["python", "java"]
new_languages = ["c++", "sql"]
languages.extend(new_languages)
print(languages)





""" 
remove()
 it delete a particular value from the list . if the value is repeat it delete the first occurrence 

"""



#ex

fruits = ["apple","banana","cherry","banana"]
fruits.remove("banana")
print(fruits)




""" 
pop()
it delete an element from the list and also return it 
"""
#ex 1 with out index

number = [10,20,30,40]
number.pop()
print(number)

# ex 2 with index 

number = [10,20,30,40]
number.pop(1)
print(number)




""" del keyword 
it use to delete an element a slice or an entire variable 
"""

# ex 1 Delete using index (position of the number )
number = [10,20,30,40]
del number[1]
print(number)


#ex 2 delete multiple elements 

number = [10,20,30,40,50,60]
del number[1:4] #1:4 is the index number 1 = 20 and 4 = 50
print(number)



""" 
#clear 
it remove element from a list and make it empty but the list is still exists
 """
 
fruits = ["Apple", "Banana", "Mango"]
fruits.clear()
print(fruits)




#list 
''' 
index()
it use find the position of the value (index number)
'''

number = [10,20,30,40,50,60]
result = number.index(20)
print(result)



""" 
count()
it show how many times the elements are appears in the list


"""

number = [10,20,30,40,50,20]
result = number.count(20)
print(result)





"""  
sort()

it arrange the element in the list in ascending or descending and the original list will change
"""



# Ascending order = smallest to large 

number = [50,40,30,20,10]
number.sort()
print(number)


# Descending order = larger to small

number = [50,30,40,10,20,60]
number.sort(reverse=True) # reverse=True – Tells Python to sort in descending order.
print(number)




""" 
reverse()

it reverse the order of elements in the original list in descending order

"""
#ex 

number = [10, 20, 30, 40, 50]
number.reverse()
print(number)


""" 
copy ()
this create an sallow copy of the program 
"""

original = [10,20,30]
copied = original.copy()
copied.append(40)
print(original)
print(copied)


#without copy

a = [10,20,30,40]
b = a
b.append(40)
print(a)
print(b)



"""  
list Iteration 🐍

in this we cover 
for loop
range() with len()
enumerate()
"""
''' 
iterating using a for loop

it mean to access each and every elements one by one
'''

fruits = ["apple", " mango", "banana"]
for fruit in fruits:
    print(fruit)
    
    
    
#Using range() and len()

#len() it return the total number from the list like  [10, 20, 30, 40] there is 4 number it give the output 4 not [10, 20, 30, 40]

number = [10, 20, 30, 40]
print(len(number))


#range() its generate a sequence through which the loop runs

for i in range(5):
    print(i)
    
    
    
    
#lets combine both of them and write an program .

fruits = ["Apple", "Banana", "Mango"]
for i in range(len(fruits)):
    print(fruits[i])
    
    
    
    
''' 
enumerate()
its return index number and it value at the same time
'''

fruits =  ["Apple", "Banana", "Mango"]
for index, fruit in enumerate(fruits):
    print(index,fruit)
    
    
    
'''  
for fruit in fruits	Only values
range(len(fruits))	Indexes
enumerate(fruits)	Indexes + values
'''





''' 
Nested lists 

when inside one list there is another list is present is called Nested lists


'''


#ex 

student = [
    ["rahul",22],
    ["abhi", 22],
    ["aman",22]
]
print(student)





#accessing elements in nested lists

student = [
     ["Rahul", 21],
    ["Amit", 22],
    ["Priya", 20]
]

print(student[0])
print(student[0][1])
print(student[0][0])




# loop through nested list
# we can use nested for loop

students = [
    ["Rahul", 21],
    ["Amit", 22],
    ["Priya", 20]
]

for student in students:
    for item in student:
        print(item)