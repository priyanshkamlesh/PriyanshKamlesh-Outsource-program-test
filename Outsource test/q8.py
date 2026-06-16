"""File Handling — Employee System: (5 Marks)
• Create 'employees.txt' and write 5 employees with salary
• Read and print the file
• Append 2 more employees
• Read and print updated file
• Check if file exists using os.path.exists()
• Delete the file"""

f = open("employee.txt" ,"w")
f.write("Pk-10000\n")
f.write("Rl-11000\n")
f.write("ss-12000\n")
f.write("pm-13000\n")
f.write("rt-14000\n")
f.close()

f = open("employee.txt" ,"a")
f.write("we-90000\n")
f.write("ru-8000")
f.close()
