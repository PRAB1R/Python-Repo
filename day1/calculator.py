# x=int(input("what is x? "))
# y=int(input("what is y? "))
#z= int(x)+ int(y)
# float, format, nearest value -------------

# x=float(input("what is x? "))
# y=float(input("what is y? "))
# z=round(x+y)
# print(f"{z:,}")
# z=round(x / y, 2)

# f string approch ----

# z=round(x / y)
# print(f"{z:.2f}")

# use of return function, types of writing power---------
def main():
    x = int(input("what is x? "))
    print(f"{x} squared is:",square(x))

def square(n):
    # return n * n
    # return n ** 2
    return pow(n, 2)

main()
