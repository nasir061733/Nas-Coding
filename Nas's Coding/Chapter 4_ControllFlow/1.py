lang = input("Enter a programming language: ").strip().lower()

match lang:
    case "javascript":
        print("You can work in web development.")
    case "python":
        print("You can work in data, AI, or automation.")
    case "php":
        print("You can work in backend development.")
    case "solidity":
        print("You can work in blockchain development.")
    case "java":
        print("You can work in mobile or enterprise development.")
    case _:
        print("Any language can lead to great opportunities.")