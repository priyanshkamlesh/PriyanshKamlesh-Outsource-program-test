"""JSON — Student Database: (5 Marks)
• Create a list of 4 students:
Each student: name, age, city, course, marks
• Save to 'students.json' with indent=4
• Read the file back
• Print only students with marks > 70
• Print total number of students"""
import json
s = [
    {"name" : "pk" , "city" : "bpl" , "age" : 21 , "course" : "AIML" , "Marks" : 80},
    {"name" : "sk" , "city" : "bpl" , "age" : 20 , "course" : "chemical" , "Marks" : 85},
    {"name" : "nk" , "city" : "bpl" , "age" : 22 , "course" : "CSE" , "Marks" : 70},
    {"name" : "mk" , "city" : "bpl" , "age" : 20 , "course" : "Electrical" , "Marks" : 75},
]

file = open("student.json" ,"w")
json.dump(s,file,indent=4)
file.close()

file = open("student.json" , "r")
data = json.load(file)
file.close()

for stu in data:
    if stu["Marks"]>70:
        print(stu["name"])
print("Total numbers of students are : " , len(data))