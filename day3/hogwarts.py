# students = ["Hermione", "Harry", "Ron"]

# print(students[0])
# print(students[1])
# print(students[2])

# for student in students:
#     print(student)

# for i in range(len(students)):
#     print(i + 1, students[i])

# uses of dict --------

# students = ["Hermione", "Harry", "Ron", "Draco"]
# houses = ["Grafindor", "Grafindor", "Grafindor", "Slytherin"]

# students = {
#     "Hermione": "Graffindor",
#     "Harry": "Graffindor",
#     "Ron": "Graffindor",
#     "Draco": "Slytherin"}

# # print(students["Hermione"])
# # print(students["Harry"])
# # print(students["Ron"])
# # print(students["Draco"])

# for student in students:
#     print(student, students[student], sep=', ')

students = [
    {"name": "Hermione", "house": "Graffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Graffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Graffindor", "patronus": "Jack Russel Terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None}
]
for student in students:
    print(student["name"], student["house"], student["patronus"])