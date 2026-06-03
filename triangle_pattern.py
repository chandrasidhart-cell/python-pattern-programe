#  Triangle Pattern

n = int(input("Enter number of rows: "))

row = n

while row >= 1:
    col = 1

    while col <= row:
        print("*", end=" ")
        col += 1

    print()
    row -= 1
