marks = 85

if marks >= 40:
    print("Pass")

if marks >= 90:
    print("Excellent")
    
#output Pass






age = 16

if age >= 18:
    print("You can drive")
else:
    print("You cannot drive")
    
    
# output You cannot drive 

marks = 35

if marks >= 90:
    print("A Grade")

elif marks >= 75:
    print("B Grade")

elif marks >= 40:
    print("C Grade")

else:
    print("Fail")
    
#output fail







#for loop with a string

#in this we see for loop with string how it works
name = "Abhi"
for letter in name:
    print(letter)
    
    
    
#predict 
word = "PYTHON"

for letter in word:
    print(letter)
    
    
#for loop with if

number = [10,15,20,25,30]

for num in number:
    if num % 2 ==0:
        print(num)
        
        
#predict it 

number = 2
while number <= 10:
    print(number)
    number = number + 2
    
    
    
    
    
#this also 

x = 10
while x >= 1:
    print(x)
    x = x - 2
    
    
    
    

    
    
    
#break 

count = 1
while count <= 10:
    if number == 3:
        break
    print(count)
    count = count + 1
    
    
#q 
number = 1

while number <= 5:
    print(number)
    if number == 3:
        break
    number = number + 1
    
    # in this if break come first then it print 12 because is this print come first so it print 123
    
    
  #ex  
    
for i in range(1, 6):
    if i == 4:
        continue
    print(i)
    
    
    
    
 #ex   
number = 0

while number < 5:
    number += 1

    if number == 2:
        break

    print(number)
    
    
    
#ex 
number = 0

while number < 5:
    number += 1

    if number == 2:
        continue

    print(number)
    
    
    
    
    
    #q
    
    for i in range (1,6):
        if i == 3:
            pass 
        print(i)
        
        
#it print 3 also 




#first question
i = 1
while i <= 10:
   if i == 3:
       i+=1
       continue
   if i == 7:
       break
   print(i)
   i +=1
    
        
#second question
marks = [45, 0, 78, 32, 90, 0, 85]
for mark in marks:
    if mark == 0:
        continue
    if mark == 90:
        break
    print(mark)


# third question

for i in range(1,6):
    for j in range(1 , i + 1):
        print(j, end=" ")
    print()

    
    
    
    
