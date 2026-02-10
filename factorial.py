def factorial_iterative(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

while True:
    print("\n--- Factorial Mini Project ---")
    print("1. Factorial using Iteration")
    print("2. Factorial using Recursion")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        num = int(input("Enter a number: "))
        if num < 0:
            print("Factorial is not defined for negative numbers.")
        else:
            print(f"Factorial of {num} is {factorial_iterative(num)}")

    elif choice == 2:
        num = int(input("Enter a number: "))
        if num < 0:
            print("Factorial is not defined for negative numbers.")
        else:
            print(f"Factorial of {num} is {factorial_recursive(num)}")

    elif choice == 3:
        print("Thank you! Exiting program.")
        break

    else:
        print("Invalid choice. Try again.")
