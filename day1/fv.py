# ask user for their name -----

#name = input("what is your name? ").strip().title()
# print("hello,",name)
# print("hello, "+ name)

# uses of sep, end, f ---

# print("hello,",name, sep='**')
# print("hello,", end=" ")
# print(name)
#print(f"hello, {name}")

#parameters ---
#avoid whitespace from str and captalize user's name---

#name=name.capitalize()
#name=name.strip().title()

# split user's first name and last name ---------

# first, last = name.split(" ") 
# print(f"hello, {first}")
"""
is a comment
"""
# def function -------------

# def hello(to="world"):
#     print("hello",to)

# hello()
# name =input("what is your name? ")
# hello(name)

# use case------
def main():
    name=input("what is your name? ")
    hello()

def hello():
    # print("hello",name)
    print("hello")

main()
