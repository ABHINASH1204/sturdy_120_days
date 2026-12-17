#if Statement
"""
an (if) statement executes a block of code only when a give condition is true


if condition :
 # code to execute

lets breakdown  it 

if - it check the condition 
condition - to which it check
: it say that now the code inside the condition will start
indentation(4 spaces) - it says which code is inside if

 
"""

#ex
age = 20
if age >= 18:
    print("you are eligible to vote")
    
#it is true so it give the output if it not true it will show nothing

age = 15
if age >= 18:
    print("You are eligible to vote") 
    
#it shows nothing because it is false 

# = is use to assignment and == use to compare



"""   
if-else statement 

in this if the condition is true (if) condition will run or if it is false (else) condition will run 


Syntax 

if condition :
  # if it true this will execute 
else : 
# if false this will execute 



"""

#ex
marks = 30

if marks >= 40:
    print("pass")
else :
    print("fail")
    
    
    
    
    
    

"""  
if elif else

elif mean else if 

when the first condition is false then we check the next condition for that we use elif

"""

marks = 80

if marks >= 90:
    print("A grade")
elif marks >= 75:
    print("B grade")
elif marks >= 40:
    print("C grade")

else:
    print("fail")
    
    
# if elif else main jo phli condition true hoti hai , sirf uska block execute hota hai


#else execute then when if and elif condition is false


"""   
Nested if 


an if is inside another if statement is called nested if

"""
age = 21
has_learner_license = True

if age  >= 18:
    print("Age requirement satisfied")
    
    if has_learner_license:
        print("you can apply for driving license")
        
    else:
        print("first apply for driving license")
        
else:
    print("you are under age")
        
        
        
        
"""
for loop 

for loop is use to execute a block of code repeatedly over a sequence of items

"""

#with example
# to print my name with out a for loop we have to write it like this 

print("Abhi")
print("Abhi")
print("Abhi")
print("Abhi")
print("Abhi")
    
    
#with for loop we can write it like this

for i in range(5):
    print("Abhi")
    
    
""" 
range()
it give use sequence of number from which through loop works

"""
#ek 
for i in range(5):
    print(i)
    
#in range count down starts from 0 and end in 5 if we write range(5)

'''  
lets see it with an different example

'''
for i in range(3):
    print(i)
    
    
    
#ex 
for i in range(2,8):
    print(i)
#here it starts from 2 to 7

#range(start,stop,step)

for i in range(2,9,2):
    print(i)



"""   
Nested for Loop

when we write one for loop inside another for loop is called nested for loop

"""

#ex

for i in range(2):
    for j in range(3):
        print("hello")
        
        


#sets print stars
for i in range(1, 5):
    for j in range(1, i + 1):
        print(i, end=" ")
    print()
    
    
    

for i in range(1, 5):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
        
        
        
for i in range(1, 5):
    for j in range(5, i, -1):
        print(j, end=" ")
    print()
    
    
    
    
for i in range(1,6):
    for j in range(1,i + 1):
        print(j, end=" ")
    print()
    
    
    
    
for i in range(1, 6):
    for j in range(5, i - 1, -1):
        print(j, end=" ")
    print()
    
    
    
for i in range(1, 6):
    for j in range(1, i + 1):
        print(i * j, end=" ")
    print()
    
#up above is some example of nested for loop




"""  
while loop:

when a condition is true while loop execute a block of code repeatedly 

"""

#ex 


count = 1
while count <= 5:
    print(count)
    count = count + 1
    
    
    
#break statement
# break is use to stop the loop immediately wether the condition is true


#ex

count = 1
while count <=10:
    if count == 5 :
        break
    print(count)
    count = count + 1




    """
    - break = loop ko poori tarah stop karo.
- continue = sirf current round skip karo.
    """


""" continue 

it skips the current iteration and moves to the next iteration in loop 
"""

#ex 
for i in range(1,6):
    if i == 3:
        continue 
    print(i)
