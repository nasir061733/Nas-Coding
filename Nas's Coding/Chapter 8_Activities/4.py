def gross_pay(hours, rate):
    return hours * rate

# Employee 1
hrs1 = float(input("Enter hours worked (Employee 1): "))
rate1 = float(input("Enter hourly rate (Employee 1): "))
print("Gross Pay:", gross_pay(hrs1, rate1))

# Employee 2
hrs2 = float(input("Enter hours worked (Employee 2): "))
rate2 = float(input("Enter hourly rate (Employee 2): "))
print("Gross Pay:", gross_pay(hrs2, rate2))
