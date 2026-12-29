import csv

# with open ("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         print(f"{name} is in {house}")

#         # row = line.rstrip().split(",")
#         # print(f"{row[0]} is in {row[1]}")
    

# students=[]

# with open("students.csv") as file:
#     for line in file:
#         name, house=line.rstrip().split(",")
#         students.append(f"{name} is in {house}")
# for student in sorted(students):
#     print(student)

#----------------------------------------------------------

# students=[]

# with open("students.csv") as file:
#     for line in file:
#         name, house=line.rstrip().split(",")
#         # student = {}
#         # student["name"] = name
#         # student["house"] = house
        
#         # (alternative)

#         student= {"name": name, "house": house}
#         students.append(student)

# # def get_house(student):
# #     return student["house"]

# # # def get_name(student):
# # #     return student["name"]

# # for student in sorted(students, key = get_house, reverse= False):
# #     print(f"{student['name']} is in {student['house']}")

# # lambda function ------------------------------

# for student in sorted(students, key = lambda student: student["name"]):
#     print(f"{student['name']} is in {student['house']}")

#-----------------------------------

# import csv

# students=[]

# with open("students.csv") as file:
#     reader = csv.reader(file)
#     reader = csv.DictReader(file)

#     # for name, home in reader:
#     #     students.append({"name": name, "home": home})
#     for row in reader:
#         students.append(row)

# for student in sorted(students, key = lambda student: student["name"]):
#     print(f"{student['name']} is in {student['home']}")

# user input to csv ---------------------------------------------

import csv

name = input("whats name? ")
home = input("whats home? ")

with open("students.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames= ["name", "home"])
    writer.writerow({"home":home, "name":name})

