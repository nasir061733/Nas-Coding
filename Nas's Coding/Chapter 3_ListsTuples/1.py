snacks = ["chips", "doritos", "snickers", "twix", "pringles", "kitkat", "oreo"]  # String list
print(snacks)
# ['chips', 'doritos', 'snickers', 'twix', 'pringles', 'kitkat', 'oreo']

popped_snack = snacks.pop()  # pops the last element
print(snacks)
# ['chips', 'doritos', 'snickers', 'twix', 'pringles', 'kitkat']
print(popped_snack)
# 'oreo'

first_snack = snacks.pop(0)  # pops element at index 0
print("The first snack is:", first_snack)
# The first snack is: chips

print(snacks)
# ['doritos', 'snickers', 'twix', 'pringles', 'kitkat']
