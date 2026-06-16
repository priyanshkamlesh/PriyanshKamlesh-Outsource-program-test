""". Set & Dictionary Operations: (6 Marks)
• Create a set of 6 students (with 2 duplicates)
• Print set — duplicates automatically removed
• Add 2 new students to set
• Create a dictionary of 4 students with their marks
• Loop through dictionary:
→ marks >= 75: print 'Distinction'
→ marks >= 60: print 'Pass'
→ marks < 60 : print 'Fail"""

stu = ["Rahul", "Priya" ,"Rohan" ,"Rahul" , "Priya" , "Aman"]
print(stu)
stu.append("Vikas")
stu.append("shivam")

dic = {
    "Priyansh" : 90,
    "Shivam" : 89,
    "Vikas" : 88,
    "Sachin" : 87
}

for name , marks in dic.items():
    if marks >= 75 :
        print("Distinction")
    elif marks >=60 :
        print("Pass")

    elif marks < 60 :
        print("Fail")
