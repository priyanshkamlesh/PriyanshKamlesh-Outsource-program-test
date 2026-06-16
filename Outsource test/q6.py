"""List & Tuple Operations: (4 Marks)
• Create a list of 8 city names
• Print first 4 cities
• Print last 4 cities
• Add a new city at end
• Remove the first city
• Convert list to tuple and print"""

Names = ["Bhopal" ,"Indore" ,"Mumbai" ,"Delhi" ,"Pune" , "Nagpur" ,"Chennai" , "Kanpur"]


for name in Names[:4]:
   print(name)

for last in Names[5:]:
    print(last)



Names.append("Bengalore")

Names.pop(0)

tuples = tuple(Names)
print(tuples)