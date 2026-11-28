# Name: Jay-R Cadorna
# Section: IV-BSIT A
# Activity: P6 - Recursion Toolkit
# Date: November 28, 2026

def factorial(n):
    # Base case: 0 or 1 returns 1. Recursive call: factorial(n - 1).
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    # Base cases: n=0 returns 0, n=1 returns 1. Recursive calls: fibonacci(n-1) and fibonacci(n-2).
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

def sum_numbers(n):
    # Base case: n <= 0 returns 0. Recursive call: sum_numbers(n - 1).
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)

def search(items, target):
    # Base case: empty list returns False. Recursive call searches the remaining list.
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)

def get_integer(prompt, minimum=0):
    while True:
        try:
            value = int(input(prompt))
            if value < minimum:
                print(f"Enter a value of at least {minimum}.")
                continue
            return value
        except ValueError:
            print("Please enter a whole number.")

def main():
    while True:
        print("\n=== RECURSION TOOLKIT ===")
        print("1. Factorial\n2. Fibonacci\n3. Sum 1 to n\n4. Recursive list search\n5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            n = get_integer("Enter n (0 or greater): ")
            print(f"{n}! = {factorial(n)}")
        elif choice == "2":
            n = get_integer("How many Fibonacci terms? ", 1)
            sequence = [fibonacci(i) for i in range(n)]
            print("Sequence:", sequence)
            print(f"Term {n} = {fibonacci(n - 1)} (using zero-based index)")
        elif choice == "3":
            n = get_integer("Enter n (0 or greater): ")
            print(f"Sum from 1 to {n} = {sum_numbers(n)}")
        elif choice == "4":
            raw = input("Enter list items separated by commas: ")
            items = [item.strip() for item in raw.split(",")]
            target = input("Target to find: ").strip()
            print("Found:", search(items, target))
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
