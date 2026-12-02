# print("#")
# print("#")
# print("#")

# for _ in range(3):
#     print("#")

# def main():
#     print_column(3)

# def print_column(height):
#     print("#\n" * height, end="")
#     # for _ in range(height):
#     #     print("#")
# main()

# def main():
#     row_column(4)

# def row_column(width):
#     print("#" * width)
#     # for _ in range(width):
#     #     print("#")
# main()

# def main():
#     row_column(3)

#string multiplication 
# def row_column(size):
#     for i in range(size):
#         print("#" * size)

# # def row_column(size):
# #     for i in range(size):
# #         for j in range(size):
# #             print("#", end="")
# #         print()
  
# main()

def main():
    number = int(input("what's number? "))
    row_column(number)

def row_column(size):
    for i in range(size):
        print_row(size)

def print_row(width):
    print("*" * width)

main()
