name = input("Qual seu nome? ")

match name:
    case "Harry"| "Ron" | "Hermione":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")