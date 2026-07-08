def print_pyramid(rows):
    for i in range(rows):
        # Print spaces
        print(" " * (rows - i - 1), end="")
        # Print stars
        print("*" * (2 * i + 1))

if __name__ == "__main__":
    try:
        num_rows = int(input("Enter the number of rows for the pyramid: "))
        if num_rows <= 0:
            print("Please enter a positive integer.")
        else:
            print_pyramid(num_rows)
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
