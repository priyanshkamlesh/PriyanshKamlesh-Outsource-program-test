""" Create a Student Registration System: (5 Marks)
• Create your own exception: InvalidAgeError
• Create your own exception: InvalidMarksError
• Ask user to enter: name, age, marks
• If age < 15 or age > 30 → raise InvalidAgeError
• If marks < 0 or marks > 100 → raise InvalidMar
If valid → print 'Student registered successfully!'
• Handle both exceptions and add finally block."""

class InvalidAgeError(Exception):
    pass

class InvalidMarksError(Exception):
    pass

try:
    name = input("Enter Your name : ")
    age = int(input("Enter your Age : "))
    marks = int(input("Enter your marks : "))

    if age < 15 and age > 30:
        raise InvalidAgeError("Age is in between 15 to 30 ")
    
    if marks < 0 and marks >100:
        raise InvalidMarksError("Marks should be in between 0 to 100")
    
except InvalidAgeError as ae:
    print("Invalid age" , ae)

except InvalidMarksError as me :
    print("Invalid marks" , me)
finally:
    print("Student registered successfully!!")