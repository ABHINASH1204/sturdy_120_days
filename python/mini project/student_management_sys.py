# STUDENT PERFORMANCE ANALYZER



students = {
    101: {
        "name": "Rahul",
        "marks": {"Python": 85, "SQL": 78, "DSA": 90}
    },
    102: {
        "name": "Aman",
        "marks": {"Python": 67, "SQL": 89, "DSA": 72}
    },
    103: {
        "name": "Rohit",
        "marks": {"Python": 92, "SQL": 95, "DSA": 88}
    },
    104: {
        "name": "priya",
        "marks": {"Python": 45, "SQL": 56, "DSA": 62}
    },
     105: {
            "name": "sneha",
            "marks": {"Python": 88, "SQL": 91, "DSA": 96}
        }
}

# Step 2: Create variables to store results

student_name = []
subjects = set()

highest_total = 0
topper_name = ""

class_total = 0
 
 
# Step 3: Process student records

for roll_no, details in students.items():
    
    name = details["name"]
    marks = details["marks"]
    
    
    # store student name
    
    student_name.append(name)
    
    # store subject name
    for subject in marks:
        subjects.add(subject)
        
    #calculate total marks
    total = 0
    
    for mark in marks.values():
        total = total + mark
        
        
    #calculate average marks
    average = total/len(marks)
        
        
    #Add to class total
    class_total = class_total + total
    
    #find topper
    if total > highest_total:
        highest_total = total
        topper_name = name
        
        
        
        
    #Display individual report
    print("\n-----------------------")
    print("Roll Number:", roll_no)
    print("Student Name:", name)
    print("Marks:", marks)
    print("Total Marks:", total)
    print("Average Marks:", round(average,2))
    
    
    # find student scoring 80 in python 
    if marks["Python"]>80:
        print("Python Scorer:", name)
    
    #find students with scoring above 80 in python 
    if average >= 75 :
        print("Good Academic Performance :", name)
        
        
    # calculate class average 
    total_students = len(students)
    class_average = class_total / total_students
    
    
    #Display final class report
    
    print("\n========== CLASS REPORT ===========") 
    print("Total Students:", total_students)
    print("Student Name:", student_name)
    print("Available Subjects:", subject)
    print("Class Total Marks:", class_total)
    print("Class Average:", round(class_average,2))
    print("Topper:", topper_name)
    print("Highest Total Marks:", highest_total)
    
print("==================================")
    
        
   
        