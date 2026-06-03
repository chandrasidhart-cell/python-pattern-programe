# Cube of Odd Elements in a List

size = int(input("Enter list size: "))

numbers = []

for x in range(size):
    value = int(input("Enter number: "))
    numbers.append(value)

cubes = []

for value in numbers:
    if value % 2 != 0:
        cubes.append(value * value * value)

print("\nNumbers:", numbers)
print("Cubes of Odd Numbers:", cubes)
