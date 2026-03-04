

n = int(input("Enter the number of rows for the upper half: "))

# Upper half (including the middle row)
for i in range(1, n + 1):
    # Print spaces
    for j in range(n - i):
        print(" ", end="")
    # Print asterisks
    for k in range(2 * i - 1):
        print("*", end="")
    print()

# Lower half
for i in range(n - 1, 0, -1):
    # Print spaces
    for j in range(n - i):
        print(" ", end="")
    # Print asterisks
    for k in range(2 * i - 1):
        print("*", end="")
    print()
