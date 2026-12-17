""" Write a program that:
1. Creates a list of five of your favourite programming languages.
2. Prints the complete list.
3. Prints the first language.
4. Prints the third language.
5. Prints the last language using negative indexing."""

fab_lng = ["python", " java", "sql", "c++"]
print(fab_lng)
print(fab_lng[0])
print(fab_lng[2])
print(fab_lng[-1])



""" Write code to:
1. Print the first three elements.
2. Print the last three elements.
3. Print elements from index 2 to index 5 (excluding 5).
4. Print every second element.
5. Print the list in reverse order."""

marks = [45, 67, 89, 34, 90, 56, 78]
print(marks[:3])
print(marks[-3:])
print(marks[2:5])
print(marks[::2])
print(marks[::-1])





#que 


number = [10,20,30,40,20]
number.remove(20)
print(number)





#Q2 
numbers = [5, 10, 15, 20, 25]

removed = numbers.pop(2)

print(numbers)
print(removed) 

#what will be the output 
#[5, 10, 20, 25]
#15



#Q3 what will be the output
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

del fruits[1:3]

print(fruits)

#output = ['Apple', 'Orange', 'Grapes']




#Q4 what will be the output 
numbers = [10, 20, 30, 40]
numbers.clear()
numbers.append(50)
print(numbers)


#output will be 50





#Predict the output:
fruits = ["apple","mango","banana","mango"]
answer = fruits.index("mango")
print(answer)

#output 1



#Predict the output of this code:
marks = [45, 90, 20, 75, 60]
marks.sort(reverse=True)
print(marks)

#output [90, 75, 60, 45, 20]


#guess the output

a = [5, 10, 15]
b = a.copy()
b.append(20)
a.append(25)
print(a)
print(b)

# output = a [5, 10, 15, 25]
#          b [5, 10, 15, 20]




#Practical example: Student records

students = [
    ["Rahul", 85],
    ["Amit", 90],
    ["Priya", 95]
]
for student in students:
    print(f"Name:{student[0]}, Marks: {student[1]}")
    
    
    
    
  #PREDICT   
numbers = [
    [10, 20],
    [30, 40],
    [50, 60]
]

print(numbers[1][0])
print(numbers[2][1])

#output 30
    #   60