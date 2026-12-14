colors = ("Red", "Blue", "Green", "Yellow")

print(colors[1])
print(colors[-2])
print(colors[0])


"""Blue
   Green
    Red"""
    
    
    
    
# this is for single element tuple

a = ("python",)
b = ("python")

print(type(a))
print(type(b))




#predict the output
student = {
    "name": "Abhinash",
    "age": 22,
    "branch": "CSE"
}

student["age"] = 23
student["city"] = "Bhubaneswar"

print(student["age"])
print(student.get("city"))
print(len(student))


#Practical Example: Student Management

student = {
    101: {
        "name": "rahul",
        "age" : 22,
        "marks" : 87
    },
    
    102: {
         "name": "abhi",
          "age" : 21,
           "marks" : 67
        
    },
    
    103: {
             "name": "ab",
              "age" : 23,
               "marks" : 64
            
        }
}

for roll_no , details in student.items():
    print("roll_no:", roll_no)
    print("marks:", details["marks"])
    print("name:", details["name"])
    print("age:", details["age"])
    
    
student = {
    "student1" : {
        "name": "Rahul",
        "marks": 85
        },
     "student2" : { 
         "name" :"Aman",
         "marks": 78
            },
      "student3" : { 
          "name" :"Rohit",
           "marks": 88
             },
}
student["student2"]["marks"]=96
student["student4"] = {
    "name": "priya",
    "marks": 95
}

print(student["student1"]["marks"])

for key ,value in student.items():
    print("Name:", value["name"])
    print("Marks:", value["marks"])
    print("--------------")






    
student = {
    "student1" : {
        "name": "Rahul",
        "marks": 85
        },
     "student2" : { 
         "name" :"Aman",
         "marks": 78
            },
      "student3" : { 
          "name" :"Rohit",
           "marks": 88
             },
}
student["student2"]["marks"]=96
student["student4"] = {
    "name": "priya",
    "marks": 95
}

print(student["student1"]["marks"])

for key ,value in student.items():
    print("Name:", value["name"])
    print("Marks:", value["marks"])
    print("--------------")
    
    
total = 0

for key, value in student.items():
    total += value["marks"]
    print("total marks:", total)
    
    
average = total / len(student)
print("Average marks:",average)


highest = 0
topper = ""

for key, value in student.items():
    if value["marks"]> highest:
        highest= value["marks"]
        topper = value["name"]
        
print("Topper:", topper)
print("Highest marks:", highest)

