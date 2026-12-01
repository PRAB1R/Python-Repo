# name = input("what's your name? ").strip().title()
name = input("what's your name? ")
match name:
    case "Harry" | "Hermione" | "Ron" :
        print("Graffindor")
    # case "Harry":
    #     print("Graffindor")
    # case "Hermione":
    #     print("Graffindor")
    # case "Ron":
    #     print("Graffindor")
    case "Draco":
        print("slytherin")
    case _:
        print("who?")

