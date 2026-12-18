import sys

# print("hello, my name is", sys.argv[1])


# print("hello, my name is", sys.argv[0])

# try:
#     print("hello, my name is", sys.argv[1])
# except IndexError:
#     print("to few arguments")

# # check for error
# if len(sys.argv) < 2:
#     print("to few arguments")
# elif len(sys.argv) > 2:
#     print("to many arguments")

# # print name tags
# else:
#     print("hi, my name is ", sys.argv[1])


# # check for error
# if len(sys.argv) < 2:
#     print("to few arguments")
# elif len(sys.argv) > 2:
#     print("to many arguments")
    
# # print name tags [index error]
# print("hi, my name is ", sys.argv[1])


# sys.exit--------------
# if len(sys.argv) < 2:
#     sys.exit("to few arguments")
# elif len(sys.argv) > 2:
#     sys.exit("to many arguments")

# print("hi, my name is ", sys.argv[1])
#-------------------------
if len(sys.argv) < 2:
    print("to few arguments")

# uses of slices
# for arg in sys.argv[2:]:
#     print("hi, my name is ", arg)
for arg in sys.argv[2:-1]:
    print("hi, my name is ", arg)
