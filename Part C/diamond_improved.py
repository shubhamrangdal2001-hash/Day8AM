


def print_diamond(n):
    # Edge case: n=0 means nothing to print
    if n <= 0:
        print("Please enter a positive number.")
        return

    # Edge case: n=1 prints a single asterisk
    if n == 1:
        print("*")
        return

    # Upper half — rows go from 1 star up to (2n-1) stars
    for i in range(1, n + 1):
        # leading spaces decrease as we go up
        for j in range(n - i):
            print(" ", end="")
        # stars increase: row i gets (2i - 1) stars
        for k in range(2 * i - 1):
            print("*", end="")
        print()   # move to next line

    # Lower half — mirror of upper half, skip the middle row
    for i in range(n - 1, 0, -1):
        # leading spaces increase as we go down
        for j in range(n - i):
            print(" ", end="")
        # stars decrease: row i gets (2i - 1) stars
        for k in range(2 * i - 1):
            print("*", end="")
        print()   # move to next line


def get_valid_input():
    while True:
        try:
            n = int(input("Enter number of rows for upper half: "))
            if n < 0:
                print("Please enter a non-negative integer.")
            else:
                return n
        except ValueError:
            print("Invalid input. Please enter an integer.")


if __name__ == "__main__":
    print("=== Diamond Pattern Generator ===\n")
    n = get_valid_input()
    print()
    print_diamond(n)
