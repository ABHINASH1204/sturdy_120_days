""" 
function :
it is a reusable block of code designed to perform a particular task


to make a function we have to write (def) keyword

"""

#first ex
def greet():
    print("hello")
greet()
greet()
greet()


#parameters and arguments

def welcome(name):
    print("welcome", name)
    
welcome("rahul")
welcome("abhi")
welcome("sakshi")





#multiple parameters 
def student(name , age):
    print("name", name)
    print("age",age)
student("rahul", 23)




"""  
return statement 
it send a value back from a function tot he place where it was called



"""
#without return 
def add (a,b):
    print(a + b)
add(10,20)


#with return

def add(a,b):
    return a + b
result = add(10,20)
print(result)



"""  
positional argument 

positional argument are argument passed to a function according to the position of its parameter 

"""

#ex

def student(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("course:", course)
    
student("Rahul","22","CSE")



"""  
key argument
it mean passing values to a function using the parameter

"""

#ex

def student(name,age,course):
     print("Name:", name)
     print("Age:", age)
     print("Course:", course)
student(name="rahul", age = 22 , course = "cse")
    
    
    
    
    
"""  
Default argument
A default argument is a parameter that has a predefined value, used when no argument is provided during the function call
"""


def student(name,course="CSE"):
    print("Name:", name)
    print("Course:" ,course)
    
student("rahul")
student("anjli", "it")




"""  
variable length arguments

when we know how many function will pass in a function we use *arg

"""
#ex

def total(*numbers):
    print(numbers)
    
total(10,20,30)
total(5,10,15,20,25)





""" 
**kwargs 
**kwargs allows a function to accept any number of keyword arguments.




"""

def student(**details):
    print(details)
student(name="Rahul", age=22 ,course="CSE")



#Local and Global Variables
"""  
local a variable create inside a function is called local variable

global

a variable create out side o function is called global variable
"""
#ex global variable

name = "Rahul"
def student():
    print(name)
    
student()
print(name)


#local variable 
def student():
    age = 22
    print(age)
    
student()


#ex 

def student():
    age = 22
    print(age)
student()
#print(age) age sirf function ke andar create hua hai. Function ke bahar Python ko age nahi milta.


#ex global 

score = 10
def update():
    global score
    score = 50
update()
print(score)






""" 

lambda functions

it is a function which work in less code

"""

def add(a,b):
    return a + b
result = add(10,20)
print(result)


#with lambda 

add = lambda a, b : a + b
print(add(10,20))


#multiply 

square = lambda number : number * number 
print(square(5))





#recursion

#it is process in which a function calls itself

""" 
def hello():
    print("hello")
    hello()
hello()    this will cause an error because it call it self for ever"""


""" 
basic condition is the condition that stops recursion """

#ex

def count(number):
    if number == 0:
        return
    print(number)
    count(number - 1)
count(5)





#recursion with addition

def total(number):
    if number == 0:
        return 0
    return number + total(number -1)
print(total(4))