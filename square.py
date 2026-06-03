# Squares of User Entered Values

total = int(input("Enter how many numbers you want to enter: "))

for num in range(1, total + 1):
    value = int(input(f"Enter value {num}: "))
    result = value ** 2
    print(f"The square of {value} is {result}")
