def my_function(fname, lname, title="Mr."):
    """
    Prints a full name with an optional title.
    Makes the greeting look more formal and friendly!
    """
    full_name = f"{title} {fname} {lname}"
    print(full_name)
    print(f"Nice to meet you, {fname}!")
    print("Welcome to the program!")
    print("-" * 30)


print("=== Greeting Session Started ===\n")

my_function("Nasir", "Agum")
my_function("Eizen", "Steven", "Dr.")         
my_function("Raster", "Rasca", "Engineer")
my_function("Brix", "Pogi", "Model")
my_function(title="Prince", fname="Nasir", lname="Agum")
