
# Main Program Using the mymath Module

import mymath

while True:
    print("\n===== MATHEMATICS MODULE =====")
    print("1. Factorial")
    print("2. Check Prime Number")
    print("3. Reverse Number")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        print("Thank you!")
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice. Please try again.")
        continue

    try:
        n = int(input("Enter an integer: "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    if choice == "1":
        print("Factorial:", mymath.factorial(n))

    elif choice == "2":
        if mymath.is_prime(n):
            print(n, "is a prime number.")
        else:
            print(n, "is not a prime number.")

    elif choice == "3":
        print("Reversed number:", mymath.reverse_number(n))
