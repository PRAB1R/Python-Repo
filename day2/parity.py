# number = int(input("Number: "))

# if number % 2 == 0:
#     print("even")
# else:
#     print("odd")

# uses of boolean

def main():
    number = int(input("Number: "))
    if is_even(number):
        print("even")
    else:
        print("odd")

def is_even(n):
    return n % 2 == 0
    # return True if n % 2 == 0 else False
    # if n % 2 == 0:
    #     return True
    # else:
    #     return False

main()
