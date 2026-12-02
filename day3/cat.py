# print("meow")
# print("meow")
# print("meow")

# while ---------
# i=3
# while i != 0 :
#     print("meow")
#     i = i - 1

# i = 0
# while i < 3:
#     print("bark")
#     i += 1

# uses of for, list 

# for i in [0, 1, 2]:
#     print("meow")

# for i in range(3):
#     print("meow")

# print("meow\n" * 3, end="")

# uses of continue, break -----

# while True:
#     n = int(input("what's n? "))
#     if n > 0:
#         break
#     # if n < 0:
#     #     continue
#     # else:
#     #     break
# for _ in range(n):
#     print("meow")

def main():
    number = get_number()
    meow(number)

# def get_number():
#     while True:
#         n= int(input("what's n? "))
#         if n > 0:
#             break
#     return n

def get_number():
    while True:
        n= int(input("what's n? "))
        if n>0:
            return n

def meow(n):
    for _ in range(n):
        print("meow")

main()

