student1 = {
    'name': 'Nasir',
    'marks': ['codelab1 - 78', 'codelab2 - 82']
}

year = {
    'Year': 2030
}
print(f"the student name {student1['name']} scored the following marks:")
student1.update(year)
print(student1)