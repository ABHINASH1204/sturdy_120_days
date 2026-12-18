def welcome():
    print("Welcome to Python")
welcome()
welcome()
welcome()


def student(name):
    print("my name is " , name)
    
student("abhi")
student("rahul")
student("hahah")




#q
def student(name,age,course):
    print("name",name)
    print("age",age)
    print("course", course)
    
student("rahul", 22 , "cse")  



def calculate(a,b):
    return a + b 
total = calculate(50,30)
print(total)


def square(number):
    return number * number
result = square(5)
print(result)
    
    
    
    
#q
def introduce(name,city,age):
    print("Name:", name)
    print("City:", city)
    print("Age:", age)
introduce("abhi", "bbsr" , 22)



#Q
def employee(name,salary,department):
    print("Name:", name)
    print("salary:", salary)
    print("department:", department)
employee(name= "Aman", salary= 300000, department = "it")












#Q

def order(item, quantity = 1):
    print("Item:", item)
    print("Quantity:", quantity)
order("Pizza")
order("burger0", 3)




#q
def calculate(*number):
    result = sum(number)
    print(result)
calculate(10, 20)
calculate(5, 10, 15)
calculate(100, 200, 300, 400)




def student(**details):
    for key,value in details.items():
        print(key, ":", value)
student(name="rahul",age= 22)
student(name="abhi",course= "cse")




#predict

number = 100

def change():
    global number
    number = 200

change()
print(number)




#Q

def college():
    print("my college")
    def inner():
      print("computer science")
    inner()
    
college()




#q  
def count(number):
    if number == 0:
        return

    print(number)
    count(number - 1)

count(4)





#Q
def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)

print(factorial(5))





def factorial(n):
   if n == 0:
       return 1
   return n * factorial(n - 1)
print(factorial(5))
    
    
    #student mark calculator
    
def calculate_marks(mark1, mark2, mark3):

    # Calculate total
    total = mark1 + mark2 + mark3

    # Calculate average
    average = total / 3

    # Return both values
    return total, average


# Function calling
total, average = calculate_marks(60, 80, 100)

# Print results
print("Total marks:", total)
print("Average marks:", average)